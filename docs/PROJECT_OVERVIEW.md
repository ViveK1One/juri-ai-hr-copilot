# Juri AI — Project Overview

## What It Does

**Juri AI** is an AI-powered HR copilot that helps employees and HR teams get answers, analyze processes, and automate routine HR work. It is built as a production-oriented monorepo with:

- **HR Knowledge Assistant** — answers employee questions about policies (leave, onboarding, etc.) using AI, with RAG-ready knowledge retrieval from HR documents
- **Workflow Analyzer** — reviews HR processes (hiring, onboarding, approvals) and suggests improvements
- **Playbook Generator** — turns workflows into step-by-step HR playbooks
- **Multi-channel access** — web dashboard, plus sample **Slack** and **Microsoft Teams** bots
- **Voice Assistant** — scaffolded for future voice interactions
- **Dashboard & monitoring** — metrics, audit logs, and Grafana dashboards for observability

The AI persona is **"Juri"** — empathetic, practical, and designed to escalate to human HR/legal when policies are unclear.

## What Problem It Solves

HR teams often face:

1. **Repetitive policy questions** — employees ask the same things about leave, benefits, and procedures
2. **Scattered knowledge** — policies live in PDFs, wikis, and email, and are hard to search
3. **Manual process review** — workflows are reviewed ad hoc with little structured guidance
4. **Limited AI governance** — many HR AI tools lack audit trails, role-based access, and human-in-the-loop controls

Juri AI addresses these by providing a centralized, AI-assisted HR assistant with security, audit logging, and escalation paths so AI supports HR without replacing human judgment.

## Tech Stack

| Layer | Technologies |
|-------|--------------|
| **Backend** | Python, FastAPI, LangChain, multi-model routing (OpenAI, Anthropic, Gemini) |
| **Frontend** | React, TypeScript, Vite |
| **Database** | PostgreSQL (async via SQLAlchemy + asyncpg) |
| **Vector store** | ChromaDB (for RAG / policy search) |
| **Bots** | Slack Bolt, Microsoft Bot Framework (Teams) |
| **Auth & security** | JWT, RBAC, audit logging |
| **Observability** | Prometheus, Grafana |
| **Automation** | n8n workflow examples |
| **Deployment** | Docker Compose, GitHub Actions CI |

Architecture follows **clean architecture**: domain → application → infrastructure → API, with provider failover across multiple LLM backends.

## Summary

**Juri AI is a human-first HR copilot** that uses modern AI and a full-stack platform to make HR knowledge and workflows easier to access, while keeping security, governance, and human oversight in place.
