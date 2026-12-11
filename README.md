# RepoMedic

### Autonomous AI Repository Debugging & Repair Agent

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688)
![React](https://img.shields.io/badge/Frontend-React-61DAFB)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6)
![Gemini](https://img.shields.io/badge/LLM-Google%20Gemini-4285F4)
![LangGraph](https://img.shields.io/badge/Agent-LangGraph-orange)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57)
![Version](https://img.shields.io/badge/Version-0.4.0-yellow)
![Status](https://img.shields.io/badge/Status-Active%20Development-green)

## Overview

RepoMedic is an AI-powered software engineering agent designed to investigate, diagnose and repair bugs in Python repositories through structured reasoning, source-code retrieval, patch generation and automated test verification.

Unlike conventional coding chatbots, RepoMedic combines large language model reasoning with deterministic repository analysis, human-in-the-loop approval and controlled code execution.

The system preserves the original repository and requires explicit human approval before applying a proposed patch to a disposable workspace.

RepoMedic is being developed as an independent educational and engineering portfolio project using lightweight, zero-cost technologies.

## Key Features

- Local and public GitHub repository ingestion.
- Python Abstract Syntax Tree (AST) parsing and symbol extraction.
- Keyword-based and symbol-aware source-code retrieval.
- Gemini-powered issue investigation and root-cause analysis.
- Structured patch generation and unified diff previews.
- Deterministic patch validation.
- Human-in-the-loop patch approval and rejection.
- Automated pytest verification for trusted sample repositories.
- Bounded self-correction using test failure feedback.
- SQLite-based task persistence and LangGraph checkpoint storage.
- Provider retry handling and paused-task resumption.
- React and TypeScript repair dashboard.
- Recorded repair history and test results.
- Original source-code preservation.

## System Architecture

```mermaid
flowchart TD
    A[React TypeScript Dashboard] --> B[FastAPI Backend]
    B --> C[Repository Ingestion]
    C --> D[AST and Symbol Index]
    D --> E[Relevant Code Retrieval]
    E --> F[LangGraph Orchestration]
    F --> G[Gemini API]
    G --> H[Patch Generation]
    H --> I[Deterministic Patch Validation]
    I --> J{Human Approval}
    J -->|Approved trusted sample| K[Disposable Workspace]
    J -->|Rejected| L[Stop Task]
    K --> M[Pytest Verification]
    M --> N{Tests Passed?}
    N -->|Yes| O[Repair Report]
    N -->|No| P[Failure Feedback]
    P -->|Within Retry Budget| F
    B --> Q[(SQLite)]
    F --> R[(Graph Checkpoints)]
```

The diagram represents the current application-level workflow. LangGraph orchestrates proposal generation, while approval, execution and task lifecycle management are handled by the backend.

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React, TypeScript, Vite, CSS |
| Backend | Python 3.11, FastAPI |
| Agent orchestration | LangGraph |
| Language model | Google Gemini API |
| Model integration | Google GenAI Python SDK |
| Repository intelligence | Python AST, keyword retrieval, Git |
| Database | SQLite |
| Checkpoint storage | LangGraph SQLite Checkpointer |
| Testing | pytest |
| Version control | Git and GitHub |

## Agent Workflow

1. Import and inspect a Python repository.
2. Generate a filtered source-code snapshot.
3. Extract functions, classes and relevant symbols.
4. Retrieve code related to the reported issue.
5. Investigate the bug using Gemini.
6. Generate a structured patch proposal.
7. Validate the proposed changes deterministically.
8. Wait for explicit human approval.
9. Apply the approved patch to a disposable workspace for trusted samples.
10. Execute automated tests.
11. Analyse failures and generate revised proposals within a bounded retry budget.
12. Record the final result and execution history.

Revised patches require fresh approval before execution.

## Project Structure

```text
RepoMedic/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── repository.py
│   ├── llm.py
│   ├── repair.py
│   └── schemas.py
├── frontend/
│   ├── src/
│   │   ├── main.tsx
│   │   └── style.css
│   ├── index.html
│   ├── package.json
│   ├── package-lock.json
│   ├── tsconfig.json
│   └── vite.config.ts
├── samples/
│   ├── login/
│   ├── cart/
│   ├── calculator/
│   └── inventory/
├── tests/
├── .env.example
├── .gitignore
├── requirements.txt
├── requirements-dev.txt
├── PHASE1.md
├── PHASE2.md
├── PHASE2.1.md
├── PHASE3.md
├── PHASE4.md
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.11
- Git
- Node.js and npm
- Gemini API key from Google AI Studio

### 1. Clone the repository

```powershell
git clone https://github.com/codewithtrisha09/RepoMedic.git
cd RepoMedic
```

### 2. Configure the Python environment

Using Conda:

```powershell
conda create -n repomedic python=3.11 -y
conda activate repomedic
python -m pip install -r requirements-dev.txt
```

If the environment already exists, activate it instead of creating another one.

### 3. Configure Gemini

```powershell
Copy-Item .env.example .env
```

Update the `.env` file:

```dotenv
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=your_available_free_tier_model
REPOMEDIC_DATA=.runtime
```

Check current model availability and rate limits before selecting a model.

- [Google AI Studio](https://aistudio.google.com/)
- [Gemini API Pricing](https://ai.google.dev/gemini-api/docs/pricing)
- [Gemini API Rate Limits](https://ai.google.dev/gemini-api/docs/rate-limits)

Never commit your actual API key. RepoMedic does not automatically switch to paid APIs.

### 4. Run backend tests

```powershell
$env:LANGSMITH_TRACING = "false"
$env:LANGCHAIN_TRACING_V2 = "false"

python -m pytest -v
```

### 5. Start the backend

```powershell
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

API documentation:

http://127.0.0.1:8000/docs

### 6. Start the frontend

Open a second terminal from the project root:

```powershell
cd frontend
npm ci
npm run build
npm run dev
```

Dashboard:

http://127.0.0.1:5173

Keep both servers running while using the application.

## Sample Bug Repositories

| Sample | Bug category |
|---|---|
| Login | Missing dictionary key |
| Shopping cart | Incorrect arithmetic calculation |
| Calculator | Division by zero |
| Inventory | Incorrect boundary condition |

These intentionally buggy repositories provide controlled environments for testing the repair workflow.

## Verification Results

The following results were observed during local development on Windows 11 using Python 3.11.

| Verification | Observed result |
|---|---|
| Phase 4 backend tests | 13/13 passed |
| Backend test duration | 13.91 seconds |
| TypeScript compilation | Passed |
| Vite production build | Passed |
| Frontend build duration | 1.42 seconds |
| Dashboard-to-backend connectivity | Verified |
| Live AI-generated login repair — Phase 2.1 | Successful |
| Login repair tests — Phase 2.1 | 4/4 passed |
| Successful login repair attempts | 1 |
| Original login source preservation | Verified |
| Mocked self-correction integration | Passed |
| Application restart recovery test | Passed |
| Live provider retry and pause handling | Verified |

These are development verification results, not a comprehensive benchmark of AI repair accuracy.

Successful live repair through the Phase 4 dashboard remains pending due to observed Gemini 503 and 504 provider errors.

## Reliability and Error Handling

RepoMedic implements bounded provider retries and persistent task status management.

Temporary provider failures can pause a task rather than trigger indefinite retries. Users can resume an existing paused task through the API or dashboard.

Failed repair tests provide feedback for subsequent patch proposals. Repair attempts are bounded, and each revised patch requires explicit approval.

## Security and Privacy

- The original repository is preserved.
- Patch paths and source snippets are validated before execution.
- Automated execution is restricted to trusted synthetic fixtures.
- Other repositories receive patch proposals without local execution.
- API credentials remain in the backend environment.
- Runtime databases, credentials and local evidence are excluded from Git.
- Repository secret filtering is heuristic and requires human review.
- Free-tier Gemini may process submitted code under Google's applicable data-use policy.

**Important:** Disposable workspaces and ordinary subprocess execution are not secure sandboxes. Do not execute untrusted repository code or expose the unauthenticated backend to public networks.

## Current Limitations

- Python repositories are the primary supported language.
- Patch generation is currently single-file.
- Automated test execution is restricted to controlled fixtures.
- Docker-based isolation is not implemented.
- Native LangGraph interrupt restoration remains incomplete.
- The execution timeline is based on recorded events rather than streamed agent reasoning.
- Comprehensive benchmark evaluation remains pending.
- Successful live dashboard repair remains to be verified.

## Development Roadmap

- [x] Phase 0 — Reference architecture study (closed by project decision)
- [x] Phase 1 — Repository intelligence and backend foundation
- [x] Phase 2 — AI-powered repair and human approval
- [x] Phase 2.1 — Provider reliability and checkpoint storage
- [x] Phase 3 — Expanded fixtures and reliability integration tests
- [x] Phase 4 — React and TypeScript dashboard implementation
- [ ] Complete live dashboard repair verification
- [ ] Offline demonstration mode
- [ ] Improved execution event logging
- [ ] Benchmark dataset and comparative evaluation
- [ ] Stronger execution isolation
- [ ] Final documentation and demonstration video

Completed implementation milestones may still have outstanding verification or security work, as documented above.

## Development Documentation

- [Phase 1 — Foundation](PHASE1.md)
- [Phase 2 — Repair Agent](PHASE2.md)
- [Phase 2.1 — Reliability](PHASE2.1.md)
- [Phase 3 — Security and Expanded Repository Support](PHASE3.md)
- [Phase 4 — Full-Stack Dashboard](PHASE4.md)

## References and Acknowledgements

RepoMedic draws architectural inspiration from:

- [RepoPilot](https://github.com/harisenthil1/repopilot) — repository intelligence and agentic repair architecture.
- [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent) — lightweight software engineering agent workflows.

RepoMedic is intended as an independent educational implementation. Third-party code reuse is subject to the applicable upstream licence terms. A complete attribution and licence review is required before public release.

---

**Current release:** v0.4.0 Preview

**Project status:** Active development

Built to explore agentic AI, automated software engineering, test-driven repair and reliable human-in-the-loop AI systems.