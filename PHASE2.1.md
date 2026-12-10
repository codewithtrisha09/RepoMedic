# Phase 2.1 preview

Changes: bounded application-level retries for transient provider failures, safe exception-type/status logging, pause on 429/503, previous diff in repair feedback, explicit None-password test, SQLite LangGraph checkpoint storage for proposal generation.

Existing approval and execution endpoints are unchanged. The graph still covers proposal generation only; native interrupts, full graph resumption and additional fixtures are not implemented. Application task state remains authoritative. Checkpoint integration requires local verification because LangGraph is unavailable in the build environment. The SDK may perform its own retries in addition to application retries. No live API calls were made. The incorrect-then-correct test exercises the runner, not the full retry API loop. Only the exact built-in login fixture can execute; this is not a secure sandbox.

Windows: extract separately, copy existing .env, install requirements-dev.txt in existing Conda environment, run pytest, start uvicorn. Reimport samples/login and index before creating a task. Keep prior release and evidence. Disable external tracing with LANGSMITH_TRACING=false and LANGCHAIN_TRACING_V2=false in the server environment. Do not copy raw traceback debugging changes.
