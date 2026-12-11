# RepoMedic — Phase 1 foundation

Independent educational implementation. Python 3.11 target; local-only API. No repository code execution, patching, OpenAI, Docker or vector database.

## Windows PowerShell
Extract the ZIP and open PowerShell in RepoMedic.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
Copy-Item .env.example .env
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```
Open http://127.0.0.1:8000/docs. Do not expose this unauthenticated API to other users or networks.

## Demo
POST /repositories with `{"kind":"local","source":"samples/login"}`. Copy the returned id. POST /repositories/{rid}/index, then GET /repositories/{rid}/files and GET /repositories/{rid}/search?q=login. The sample has a deliberate missing-password bug. The source is never executed.

For planning, check https://ai.google.dev/gemini-api/docs/pricing and https://ai.google.dev/gemini-api/docs/rate-limits and your AI Studio project before choosing a model. Use a free-only project without billing. Set GEMINI_MODEL and GEMINI_API_KEY in .env and restart the server. Free-tier prompts and code may be used under Google's data policy; use only synthetic or reviewed public code. POST /repositories/{rid}/plans with `{"issue":"login crashes when password is missing","consent_to_send_public_or_synthetic_code":true}`. No automatic paid fallback. Quota errors persist a paused record; submit again manually later (new plan ID, not checkpoint resume).

## Architecture
main.py: HTTP routes; repository.py: filtered snapshots and AST; database.py: SQLite and weighted keyword retrieval; schemas.py: request and plan models; llm.py: official Google GenAI adapter. Indexing is explicit. Data lives in .runtime. Git CLI must be installed for remote ingestion. No dependency installation from imported repositories.

## Limitations and safety
This is a prototype for trusted small samples, not a sandbox. Secret filtering is heuristic and cannot guarantee absence of credentials. Review code and bug text before consenting. Local paths are user-selected; no authentication or multi-user isolation. Clone timeout is not a disk quota. Concurrent filesystem changes and malicious repositories are outside the trust model. Metadata files are indexed as text, not parsed into dependency graphs. Context is character-bounded, not exact token-counted; long snippets are truncated. No graph, patching, test runner, checkpoint resume or frontend yet. Response schemas, commit provenance, robust quotas and plan history API remain follow-up work. Gemini live calls, remote cloning and Windows/Python 3.11 have not been verified in the build environment. Tests use a mocked provider. Dependency ranges are not a tested lockfile.

## References
RepoPilot (https://github.com/harisenthil1/repopilot): uploaded licence restricts use to noncommercial personal/educational purposes. mini-SWE-agent (https://github.com/SWE-agent/mini-swe-agent): uploaded LICENSE.md is MIT. Architectural inspiration only; no source files copied. Phase 0 full audit and architecture approval remain pending.

## Phase 2 preview
See [PHASE2.md](PHASE2.md) for the repair API, limitations and verification status.

See PHASE2.1.md for current preview limitations and upgrade notes.

## Phase 3 preview
See [PHASE3.md](PHASE3.md) for supported fixtures, verification and limitations.

## Phase 4 dashboard

See [PHASE4.md](PHASE4.md) for setup, verification and limitations. Run the backend from the project root and the Vite frontend from `frontend/`.
