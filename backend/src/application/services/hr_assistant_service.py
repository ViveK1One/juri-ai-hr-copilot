from src.infrastructure.llm.multi_model_router import MultiModelRouter

JURI_SYSTEM_PROMPT = """
You are Juri, a human-first HR copilot.
Always be empathetic, practical, and safe.
Never replace legal counsel; suggest escalation to HR/legal when policy is unclear.
Keep answers concise and actionable.
""".strip()


class HRAssistantService:
    def __init__(self, model_router: MultiModelRouter) -> None:
        self._model_router = model_router

    async def answer(self, question: str, context: str = "") -> dict:
        prompt = f"Context:\n{context}\n\nEmployee question:\n{question}"
        text, usage = await self._model_router.ainvoke(JURI_SYSTEM_PROMPT, prompt)
        return {"answer": text, "provider": usage.provider, "latency_ms": usage.latency_ms, "cost_usd": usage.estimated_cost_usd}
