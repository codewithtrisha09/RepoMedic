# Phase 4 dashboard preview (0.4.0)

React + TypeScript + Vite dashboard, with plain CSS to minimize dependencies. Vite proxies /api to the local FastAPI server. No browser-side Gemini credentials. No CORS expansion. Added GET /repositories and GET /tasks for persisted history. Existing repair engine retained.

## Windows setup
From the project root in PowerShell, activate repomedic, copy your existing .env privately, install requirements-dev.txt, disable LANGSMITH_TRACING and LANGCHAIN_TRACING_V2, and run python -m pytest -v. Start python -m uvicorn app.main:app --host 127.0.0.1 --port 8000. In a second terminal cd frontend, npm install, npm run build, npm run dev. Open http://127.0.0.1:5173. Do not expose either server publicly. No authentication is provided.

## Verification
Backend: 12 passed, 1 skipped (LangGraph unavailable in build environment). npm install failed due to DNS/network restrictions; frontend typecheck, build and browser testing remain pending. No lockfile generated. No live Gemini calls. No mock UI results are presented as real. The dashboard shows recorded events after requests complete, not streamed agent internals. History is local SQLite data; copy no runtime files unless deliberately migrating stopped databases.

## Limits
Only exact trusted synthetic fixtures can execute, and only after review. Other repositories are proposal-only. The local runner is not a sandbox. Phase 3 live shopping cart repair and provider recovery remain pending; full native graph interrupts, multi-file edits and Docker are not implemented. No paid service is needed. Review code before consenting to free-tier Gemini processing. Keep .env and runtime data out of Git.
