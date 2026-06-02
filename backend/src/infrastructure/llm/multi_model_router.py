from dataclasses import dataclass
from time import perf_counter

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI

from src.core.config import settings


@dataclass(slots=True)
class ModelUsage:
    provider: str
    latency_ms: float
    estimated_cost_usd: float


class MultiModelRouter:
    def __init__(self) -> None:
        self._provider_order = [x.strip() for x in settings.fallback_order.split(",") if x.strip()]

    @staticmethod
    def _is_provider_configured(provider: str) -> bool:
        if provider == "openai":
            return bool(settings.openai_api_key)
        if provider == "anthropic":
            return bool(settings.anthropic_api_key)
        if provider == "gemini":
            return bool(settings.gemini_api_key)
        return False

    def _build_client(self, provider: str):
        if provider == "openai" and settings.openai_api_key:
            return ChatOpenAI(
                model=settings.openai_text_model,
                api_key=settings.openai_api_key,
                temperature=0.2,
            )
        if provider == "anthropic" and settings.anthropic_api_key:
            return ChatAnthropic(
                model=settings.anthropic_text_model,
                api_key=settings.anthropic_api_key,
                temperature=0.2,
            )
        if provider == "gemini" and settings.gemini_api_key:
            return ChatGoogleGenerativeAI(
                model=settings.gemini_text_model,
                google_api_key=settings.gemini_api_key,
                temperature=0.2,
            )
        raise ValueError(f"Provider unavailable: {provider}")

    def _has_any_provider(self) -> bool:
        return bool(settings.openai_api_key or settings.anthropic_api_key or settings.gemini_api_key)

    @staticmethod
    def _demo_response(user_prompt: str) -> str:
        return (
            "Juri fallback response (live model unavailable):\n\n"
            "Based on standard HR policy patterns, new employees typically accrue paid leave monthly "
            "after probation, with manager approval required for exceptions. Sick leave is usually tracked "
            "separately from vacation.\n\n"
            "For your exact policy, confirm with HR or upload your handbook PDF in Knowledge.\n\n"
            f"Your question was: {user_prompt[:500]}"
        )

    async def ainvoke(self, system_prompt: str, user_prompt: str) -> tuple[str, ModelUsage]:
        if not self._has_any_provider():
            return self._demo_response(user_prompt), ModelUsage(provider="demo", latency_ms=0.0, estimated_cost_usd=0.0)

        last_error: Exception | None = None
        error_messages: list[str] = []
        for provider in self._provider_order:
            if not self._is_provider_configured(provider):
                continue
            try:
                client = self._build_client(provider)
                start = perf_counter()
                response = await client.ainvoke([SystemMessage(content=system_prompt), HumanMessage(content=user_prompt)])
                elapsed = (perf_counter() - start) * 1000
                token_usage = {}
                if hasattr(response, "response_metadata") and isinstance(response.response_metadata, dict):
                    token_usage = response.response_metadata.get("token_usage", {}) or response.response_metadata.get(
                        "usage", {}
                    )
                estimated_cost = self._estimate_cost_usd(provider, token_usage)
                usage = ModelUsage(provider=provider, latency_ms=elapsed, estimated_cost_usd=estimated_cost)
                return str(response.content), usage
            except Exception as exc:  # noqa: BLE001
                last_error = exc
                error_messages.append(str(exc))
                continue

        err_text = " | ".join(error_messages) or str(last_error or "unknown error")
        if "insufficient_quota" in err_text or "429" in err_text or "RateLimitError" in err_text:
            return (
                self._demo_response(user_prompt)
                + "\n\nNote: OpenAI API key is set but account quota/billing is exhausted. "
                "Add billing at https://platform.openai.com/account/billing or use another provider key.",
                ModelUsage(provider="demo-quota-fallback", latency_ms=0.0, estimated_cost_usd=0.0),
            )

        # Graceful fallback for demo/dev when provider calls fail.
        return (
            self._demo_response(user_prompt)
            + f"\n\nNote: Live model call failed ({err_text[:240]}).",
            ModelUsage(provider="demo-fallback", latency_ms=0.0, estimated_cost_usd=0.0),
        )

    @staticmethod
    def _estimate_cost_usd(provider: str, usage: dict) -> float:
        # Lightweight estimator; replace with exact pricing table in production billing service.
        in_tokens = usage.get("input_tokens", usage.get("prompt_tokens", 0)) or 0
        out_tokens = usage.get("output_tokens", usage.get("completion_tokens", 0)) or 0
        rates = {
            "openai": (0.00000015, 0.0000006),
            "anthropic": (0.000003, 0.000015),
            "gemini": (0.00000035, 0.00000105),
        }
        in_rate, out_rate = rates.get(provider, (0.0, 0.0))
        return round((in_tokens * in_rate) + (out_tokens * out_rate), 8)
