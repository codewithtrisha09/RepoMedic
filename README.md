# RepoMedic

### Autonomous AI Repository Debugging & Repair Agent

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688)
![React](https://img.shields.io/badge/Frontend-React-61DAFB)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6)
![Gemini](https://img.shields.io/badge/LLM-Google%20Gemini-4285F4)
![LangGraph](https://img.shields.io/badge/Agent-LangGraph-orange)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57)
![Tests](https://img.shields.io/badge/Tests-16%20Passed-brightgreen)
![Version](https://img.shields.io/badge/Version-0.4.1-yellow)
![Status](https://img.shields.io/badge/Status-Active%20Development-green)

## Overview

RepoMedic is an AI-powered software engineering agent designed to investigate, diagnose and repair bugs in Python repositories through structured reasoning, source-code retrieval, patch generation and automated test verification.

Unlike conventional coding chatbots, RepoMedic combines large language model reasoning with deterministic repository analysis, human-in-the-loop approval, persistent task management and test-driven repair workflows.

The system preserves the original repository and requires explicit human approval before applying proposed patches to disposable workspaces.

RepoMedic supports both live Gemini-powered debugging and an offline scripted demonstration mode, enabling reliable demonstrations without depending on external API availability.

The project is being developed as an independent educational and engineering portfolio project using lightweight, zero-cost technologies.

## Key Features

### Repository Intelligence

- Local and public GitHub repository ingestion.
- Filtered repository snapshots.
- Python Abstract Syntax Tree (AST) parsing.
- Function, class and symbol extraction.
- Keyword-based and symbol-aware source-code retrieval.
- Repository indexing and file inspection.

### AI-Powered Debugging

- Gemini-powered issue investigation.
- Source-grounded root-cause analysis.
- Structured patch proposals.
- Unified diff generation and preview.
- Deterministic patch validation.
- Test failure feedback for subsequent repair proposals.

### Agent Reliability

- LangGraph-based proposal orchestration.
- Bounded repair attempts.
- SQLite-based task persistence.
- LangGraph checkpoint storage.
- Temporary provider failure handling.
- Bounded provider retries.
- Paused-task resumption.
- Recorded execution history.
- Application restart recovery.

### Human-in-the-Loop Repair

- Explicit patch approval and rejection.
- Exact-patch review confirmation.
- Fresh approval for revised patches.
- Disposable repair workspaces.
- Automated pytest verification for trusted fixtures.
- Original repository preservation.
- No automatic merge or push.

### Interactive Dashboard

- React and TypeScript frontend.
- Repository submission and indexing.
- Quick-select sample repositories.
- Bug-report submission.
- Live and offline provider selection.
- Root-cause explanation.
- Colour-coded code diffs.
- Test output and execution results.
- Task history and status indicators.
- Paused-task resumption.

### Offline Demonstration

- No Gemini API calls required.
- Clearly labelled scripted patch proposals.
- Real automated test execution.
- Intentional first-attempt failure for the shopping cart fixture.
- Revised patch generation and fresh human approval.
- Demonstration of the complete test-driven repair workflow.

## System Architecture

```mermaid
flowchart TD
    A[React TypeScript Dashboard] --> B[FastAPI Backend]
    B --> C[Repository Ingestion]
    C --> D[Filtered Repository Snapshot]
    D --> E[AST and Symbol Index]
    E --> F[Relevant Code Retrieval]
    F --> G[LangGraph Proposal Orchestration]

    G --> H{Provider Mode}
    H -->|Live| I[Google Gemini API]
    H -->|Offline Demo| J[Scripted Provider]

    I --> K[Structured Patch Proposal]
    J --> K

    I -->|Temporary Provider Failure| P[Paused Task]
    P -->|Manual Resume| G

    K --> L[Deterministic Patch Validation]
    L --> M{Trusted Execution Fixture}

    M -->|No| N[Proposal Only]
    M -->|Yes| O{Human Approval}

    O -->|Rejected| Q[Stop Task]
    O -->|Approved| R[Disposable Workspace]

    R --> S[Pytest Verification]
    S --> T{Tests Passed}

    T -->|Yes| U[Verified Repair Report]
    T -->|No| V{Retry Budget Remaining}

    V -->|Yes| W[Failure Feedback]
    W --> G
    V -->|No| X[Failure Report]

    B --> Y[(SQLite Task Storage)]
    G --> Z[(Graph Checkpoints)]
```

The diagram represents the application-level workflow. LangGraph orchestrates proposal generation, while approval, execution and task lifecycle management are handled by the backend.

## Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React, TypeScript, Vite, CSS |
| Backend | Python 3.11, FastAPI |
| Agent orchestration | LangGraph |
| Language model | Google Gemini API |
| Model integration | Google GenAI Python SDK |
| Offline provider | Deterministic scripted responses |
| Repository intelligence | Python AST, keyword retrieval, Git |
| Data validation | Pydantic |
| Database | SQLite |
| Checkpoint storage | LangGraph SQLite Checkpointer |
| Automated testing | pytest |
| Version control | Git and GitHub |
| API documentation | FastAPI Swagger UI |

## Agent Workflow

1. Import and inspect a Python repository.
2. Generate a filtered source-code snapshot.
3. Extract functions, classes and relevant symbols.
4. Retrieve source code related to the reported issue.
5. Select the configured live or offline provider.
6. Generate a structured patch proposal.
7. Validate the proposed changes deterministically.
8. Present the root cause and unified diff for human review.
9. Wait for explicit approval before trusted fixture execution.
10. Apply the approved patch to a disposable workspace.
11. Execute automated tests and capture results.
12. Generate a revised proposal if tests fail and the retry budget permits.
13. Require fresh approval for the revised patch.
14. Record the final result and execution history.

The original repository is not automatically modified.

## Operating Modes

RepoMedic provides two distinct operating modes.

| Feature | Live Gemini Mode | Offline Scripted Demo |
|---|---|---|
| Patch generation | Gemini-generated | Predefined scripted responses |
| Gemini API key | Required | Not required |
| Internet for model inference | Required | Not required |
| API quota consumption | Yes | None |
| Human approval | Required for execution | Required for execution |
| Test execution | Real pytest execution | Real pytest execution |
| Supported execution targets | Trusted fixtures | Supported synthetic fixtures |
| AI benchmark eligibility | Eligible under a controlled evaluation | Excluded |

Offline mode demonstrates the application workflow rather than independent AI reasoning. It does not silently replace the live provider when Gemini becomes unavailable.

## Offline Self-Correction Demonstration

The shopping cart sample demonstrates the complete failure-to-revision workflow without making external model requests.

### Original Bug

The shopping cart incorrectly adds the unit price and quantity.

```python
def total(price, quantity):
    return price + quantity
```

### Attempt 1 — Incorrect Scripted Proposal

The offline provider intentionally generates an incorrect subtraction-based patch.

```diff
 def total(price, quantity):
-    return price + quantity
+    return price - quantity
```

After human approval, RepoMedic executes the fixture tests.

| Test | Expected | Actual |
|---|---:|---:|
| total(5, 3) | 15 | 2 |
| total(5, 0) | 0 | 5 |

**Result:** Two failed tests, exit code 1.

### Attempt 2 — Revised Scripted Proposal

The workflow processes the failed test result and obtains the corrected scripted proposal.

```diff
 def total(price, quantity):
-    return price + quantity
+    return price * quantity
```

The revised patch requires fresh human approval before execution.

**Result:** Two passed tests, exit code 0.

### Final Outcome

- Two approved repair attempts.
- Real test failure detection.
- Revised patch proposal generated.
- Fresh human approval recorded.
- Successful final test execution.
- Original source file preserved.
- No Gemini API calls.

The proposals are intentionally scripted. The approval mechanism, repair workflow and test execution are real.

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
│
├── frontend/
│   ├── src/
│   │   ├── main.tsx
│   │   └── style.css
│   ├── index.html
│   ├── package.json
│   ├── package-lock.json
│   ├── tsconfig.json
│   └── vite.config.ts
│
├── samples/
│   ├── login/
│   ├── cart/
│   ├── calculator/
│   └── inventory/
│
├── tests/
│   ├── test_agent_integration.py
│   ├── test_dashboard.py
│   ├── test_demo.py
│   ├── test_foundation.py
│   ├── test_phase3.py
│   ├── test_reliability.py
│   └── test_repair.py
│
├── .env.example
├── .gitignore
├── requirements.txt
├── requirements-dev.txt
├── PHASE1.md
├── PHASE2.md
├── PHASE2.1.md
├── PHASE3.md
├── PHASE4.md
├── PHASE4.1.md
└── README.md
```

### Backend Module Responsibilities

| Module | Responsibility |
|---|---|
| main.py | FastAPI routes and application lifecycle |
| database.py | SQLite persistence and repository retrieval |
| repository.py | Repository ingestion, filtering and AST indexing |
| llm.py | Gemini provider integration and error handling |
| repair.py | Patch proposals, validation and repair execution workflow |
| schemas.py | Structured request and response validation |

Runtime databases, local configuration, generated evidence and repository snapshots are excluded from version control.

## Installation and Setup

### Prerequisites

- Python 3.11
- Conda or an equivalent Python environment manager
- Git
- Node.js and npm
- Gemini API key from Google AI Studio for live mode only

Docker, a dedicated GPU and a local language model are not required for the current preview.

### 1. Clone the Repository

```powershell
git clone https://github.com/codewithtrisha09/RepoMedic.git
cd RepoMedic
```

If the repository is private, authenticate using an account with access.

### 2. Configure the Python Environment

```powershell
conda create -n repomedic python=3.11 -y
conda activate repomedic
python -m pip install -r requirements-dev.txt
```

If the environment already exists, activate it instead of creating another one.

Verify dependencies:

```powershell
python -m pip check
```

### 3. Configure the Environment

```powershell
Copy-Item .env.example .env
```

For live Gemini mode, update the `.env` file:

```dotenv
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=your_available_free_tier_model
REPOMEDIC_DATA=.runtime
```

For offline demonstration mode, Gemini credentials can remain empty.

Check current model availability, pricing and rate limits before selecting a live model.

- [Google AI Studio](https://aistudio.google.com/)
- [Gemini API Pricing](https://ai.google.dev/gemini-api/docs/pricing)
- [Gemini API Rate Limits](https://ai.google.dev/gemini-api/docs/rate-limits)

Use a free-tier API project without paid billing enabled.

Never commit your actual API key. RepoMedic does not automatically switch to paid APIs.

### 4. Run Backend Tests

Disable external tracing:

```powershell
$env:LANGSMITH_TRACING = "false"
$env:LANGCHAIN_TRACING_V2 = "false"
```

Run the automated test suite:

```powershell
python -m pytest -v
```

The v0.4.1 release was verified locally with all 16 tests passing.

### 5. Start the Backend

From the project root:

```powershell
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Backend API:

http://127.0.0.1:8000

Interactive API documentation:

http://127.0.0.1:8000/docs

Health endpoint:

http://127.0.0.1:8000/health

### 6. Install and Start the Frontend

Open a second terminal from the project root:

```powershell
cd frontend
npm ci
npm run build
npm run dev
```

Open the dashboard:

http://127.0.0.1:5173

Keep both the backend and frontend servers running while using the application.

| Service | Address |
|---|---|
| FastAPI backend | http://127.0.0.1:8000 |
| Swagger API documentation | http://127.0.0.1:8000/docs |
| React dashboard | http://127.0.0.1:5173 |

## Quick Start — Offline Demonstration

The offline shopping cart demonstration is the recommended way to explore the complete repair workflow without consuming Gemini quota.

1. Start the backend and frontend.
2. Open the RepoMedic dashboard.
3. Select the **cart** quick sample.
4. Click **Import & index**.
5. Enter the following bug report:

   `Shopping cart total should multiply price by quantity, not add them.`

6. Select **Offline scripted demo** as the provider mode.
7. Click **Investigate bug**.
8. Review the deliberately incorrect initial patch.
9. Confirm the exact-patch review checkbox.
10. Click **Approve & test**.
11. Inspect the failed test results and revised proposal.
12. Review and approve the corrected patch.
13. Inspect the successful final test results and recorded history.

The task should complete after two approved repair attempts.

## Quick Start — Live Gemini Mode

1. Configure an available free-tier Gemini model and API key.
2. Start both application servers.
3. Import and index a supported synthetic repository.
4. Enter a bug description.
5. Select **Live Gemini**.
6. Review the source-code sharing notice and provide explicit consent.
7. Start the investigation.
8. Review the generated root-cause explanation and patch.
9. Approve the patch if it is appropriate for trusted fixture execution.
10. Inspect the test results.

If Gemini becomes temporarily unavailable, RepoMedic can pause the task. Use the resume action after provider availability is restored.

Do not repeatedly resume tasks during persistent provider outages.

## Sample Bug Repositories

| Sample | Bug category | Expected correction |
|---|---|---|
| Login | Missing dictionary key | Safely handle missing passwords |
| Shopping cart | Incorrect arithmetic | Multiply price by quantity |
| Calculator | Division by zero | Handle zero denominators |
| Inventory | Incorrect boundary condition | Correct stock availability comparison |

These intentionally buggy repositories provide controlled environments for testing the repair workflow.

Other Python repositories can be inspected and receive single-file patch proposals, but unrestricted local code execution is not supported.

## REST API Overview

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /health | Backend health check |
| POST | /repositories | Import a repository |
| GET | /repositories | List imported repositories |
| GET | /repositories/{id} | Retrieve repository details |
| POST | /repositories/{id}/index | Index repository source |
| GET | /repositories/{id}/files | List indexed files |
| GET | /repositories/{id}/search | Search repository source |
| POST | /repositories/{id}/plans | Generate an investigation plan |
| POST | /repositories/{id}/tasks | Create a debugging task |
| GET | /tasks | List recorded tasks |
| GET | /tasks/{id} | Retrieve task details |
| POST | /tasks/{id}/approval | Approve or reject a proposed patch |
| POST | /tasks/{id}/resume | Resume a paused task |

Refer to the generated Swagger documentation for exact request and response schemas.

## Task Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Generating
    Generating --> Paused: Temporary provider failure
    Paused --> Generating: Resume task
    Generating --> ProposalOnly: Execution restricted
    Generating --> AwaitingApproval: Valid proposal
    Generating --> Failed: Unrecoverable error
    AwaitingApproval --> Testing: Human approval
    AwaitingApproval --> Rejected: Human rejection
    Testing --> Complete: Tests pass
    Testing --> Generating: Tests fail and retry remains
    Testing --> Failed: Retry budget exhausted
    Complete --> [*]
    Failed --> [*]
    Rejected --> [*]
    ProposalOnly --> [*]
```

This is a conceptual lifecycle diagram. Some intermediate processing stages are application operations rather than separately persisted API status values.

## Verification Results

The following results were observed during local development on Windows 11 using Python 3.11.

### Application Regression Tests

| Release | Tests passed |
|---|---:|
| Phase 1 — Foundation | 2/2 |
| Phase 2 — Repair agent | 4/4 |
| Phase 2.1 — Reliability | 6/6 |
| Phase 3 — Expanded repository support | 12/12 |
| Phase 4 — Dashboard | 13/13 |
| Phase 4.1 — Offline demonstration | 16/16 |

Latest regression test result:

```text
16 passed in 21.16s
```

### Frontend Verification

| Verification | Observed result |
|---|---|
| TypeScript compilation | Passed |
| Vite production build | Passed |
| Phase 4.1 frontend build duration | 1.11 seconds |
| Dashboard rendering | Verified |
| Dashboard-to-backend connectivity | Verified |
| Repository import and indexing through UI | Verified |
| Offline repair through dashboard | Verified |
| Revised patch approval through UI | Verified |

### Live AI Repair Verification

The login sample was successfully repaired using live Gemini responses during Phase 2.1.

| Metric | Observed result |
|---|---|
| Root-cause identification | Successful |
| Gemini-generated patch | Successful |
| Approved repair attempts | 1 |
| Repair tests | 4/4 passed |
| Test execution duration | 2.421 seconds |
| Original source preservation | Verified |

### Offline Self-Correction Verification

| Metric | Observed result |
|---|---|
| Initial repair tests | 2 failed |
| Initial test exit code | 1 |
| Initial execution duration | 0.86 seconds |
| Revised repair tests | 2 passed |
| Final test exit code | 0 |
| Final execution duration | 0.70 seconds |
| Total approved repair attempts | 2 |
| Fresh approval for revised patch | Verified |
| Original source preservation | Verified |
| Gemini API calls during offline demo | 0 |

### Reliability Verification

- Mocked self-correction integration test passed.
- Application restart recovery test passed.
- Trusted fixture identity validation passed.
- Function signature protection test passed.
- Unsupported offline fixture rejection passed.
- Offline demonstration API integration test passed.
- Live provider retry and graceful pause behaviour verified.

These are development verification results, not comprehensive measurements of AI repair accuracy.

Successful live repair through the dashboard remains pending due to previously observed Gemini 503 and 504 provider errors.

## Reliability and Error Handling

RepoMedic implements bounded provider retries and persistent task status management.

Temporary provider failures can pause a task rather than trigger indefinite retries. Existing paused tasks can be resumed through the API or dashboard.

Failed repair tests provide feedback for subsequent patch proposals. Repair attempts are bounded, and each revised patch requires explicit human approval.

The application distinguishes between model-provider failures and software repair failures.

Provider failure summaries are recorded in task history. Detailed per-request retry event persistence remains future work.

## Security and Privacy

RepoMedic is designed around explicit developer control.

### Implemented Controls

- Original repository preservation.
- Deterministic patch path and source-snippet validation.
- Function signature protection.
- Trusted fixture identity validation.
- Human approval before patch execution.
- Fresh approval for revised patches.
- Disposable repair workspaces.
- Application-controlled fixture tests.
- Restricted local execution.
- Backend-only API credential storage.
- Runtime database and evidence exclusion from Git.
- No automatic repository merge or push.

### Important Security Boundaries

Disposable workspaces and ordinary subprocess execution are not secure sandboxes.

Automated execution is restricted to controlled synthetic fixtures. Other repositories receive patch proposals without unrestricted local execution.

Secret filtering is heuristic and cannot guarantee the absence of sensitive information.

Review repository source code and bug descriptions before consenting to live model requests. Free-tier Gemini may process submitted code and prompts under Google's applicable data-use policy.

Do not submit private repositories, credentials, passwords, API keys or sensitive source code.

The backend is intended for local development and is not authenticated for public or multi-user deployment.

Do not expose the application to untrusted networks.

## Resource-Aware Architecture

RepoMedic is designed to run on resource-constrained development hardware.

The application has been developed and tested on a Windows 11 laptop with approximately 8 GB RAM and an Intel Core i3 processor.

The architecture prioritises:

- Cloud-based model inference rather than local LLM execution.
- Lightweight Python dependencies.
- SQLite instead of a separate database server.
- Deterministic AST and keyword retrieval instead of a vector database.
- Minimal frontend dependencies.
- Small synthetic repositories.
- Local execution history and checkpoint storage.

No paid hosting, cloud GPU, paid vector database or OpenAI API is required.

## Evaluation Strategy

A comprehensive benchmark is planned to evaluate RepoMedic across diverse Python software bugs.

The intended evaluation will compare:

| Configuration | Description |
|---|---|
| Baseline A | Gemini without repository retrieval |
| Baseline B | Gemini with relevant source-code retrieval |
| Baseline C | Gemini with repository tools and test verification |
| RepoMedic | Full repair workflow with bounded self-correction |

Planned evaluation metrics include:

- Root-cause accuracy.
- Patch validity.
- Verified resolution rate.
- Regression rate.
- First-attempt success rate.
- Average repair attempts.
- Execution latency.
- Trace completeness.

Offline scripted demonstrations and mocked provider tests will be excluded from live AI benchmark scores.

No comprehensive benchmark results are claimed in the current release.

## Current Limitations

- Python is the primary supported repository language.
- Patch generation currently supports single-file changes.
- Automated execution is restricted to controlled synthetic fixtures.
- Docker-based secure isolation is not implemented.
- Native LangGraph interrupt restoration remains incomplete.
- LangGraph currently orchestrates proposal generation rather than the entire task lifecycle.
- Detailed provider retry event persistence remains incomplete.
- The execution timeline displays recorded events rather than streamed agent reasoning.
- Successful live Gemini-driven self-correction requires further verification.
- Successful live repair through the dashboard remains pending.
- Comprehensive benchmark evaluation has not been completed.
- The frontend is functional but final visual and accessibility refinements remain planned.
- Python dependency ranges are not a fully reproducible lockfile.
- The application is a local development preview, not a production-ready multi-user service.

## Development Roadmap

### Completed Implementation Milestones

- [x] Phase 0 — Reference architecture study (closed by project decision)
- [x] Phase 1 — Repository intelligence and backend foundation
- [x] Phase 2 — AI-powered repair and human approval
- [x] Phase 2.1 — Provider reliability and checkpoint storage
- [x] Phase 3 — Expanded fixtures and reliability integration tests
- [x] Phase 4 — React and TypeScript dashboard
- [x] Phase 4.1 — Offline demonstration and test-driven repair workflow

### Upcoming Milestones

#### Phase 5 — End-to-End Verification and Reliability

- [ ] Successful live repair through the dashboard
- [ ] Live AI-driven self-correction verification
- [ ] Multi-file patch support
- [ ] Retry exhaustion and quota recovery testing
- [ ] Improved execution event logging
- [ ] Stronger execution security and isolation
- [ ] Native LangGraph checkpoint restoration
- [ ] Patch export functionality

#### Phase 6 — Benchmarking and Evaluation

- [ ] Diverse Python bug benchmark dataset
- [ ] Baseline Gemini comparison
- [ ] Repository retrieval evaluation
- [ ] Test-driven repair evaluation
- [ ] Measured performance results
- [ ] Failure analysis and evaluation report

#### Phase 7 — Frontend Refinement

- [ ] Premium developer-tool interface
- [ ] Improved code diff viewer
- [ ] Enhanced execution timeline
- [ ] Responsive layout improvements
- [ ] Accessibility and usability refinements

#### Phase 8 — Portfolio Completion

- [ ] Final architecture documentation
- [ ] Security documentation
- [ ] Dashboard screenshots
- [ ] Demonstration video
- [ ] Final project report
- [ ] Licence and attribution review
- [ ] Public portfolio release

Completed implementation milestones may still have outstanding verification or security work, as documented in the limitations section.

## Development Documentation

- [Phase 1 — Foundation](PHASE1.md)
- [Phase 2 — Repair Agent](PHASE2.md)
- [Phase 2.1 — Reliability](PHASE2.1.md)
- [Phase 3 — Security and Expanded Repository Support](PHASE3.md)
- [Phase 4 — Full-Stack Dashboard](PHASE4.md)
- [Phase 4.1 — Offline Demonstration](PHASE4.1.md)

## References and Acknowledgements

RepoMedic draws architectural inspiration from:

- [RepoPilot](https://github.com/harisenthil1/repopilot) — repository intelligence, structured patch generation and agentic repair architecture.
- [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent) — lightweight software engineering agent workflows and iterative execution.

RepoMedic is intended as an independent educational implementation. Third-party code reuse is subject to the applicable upstream licence terms.

A complete attribution and licence review is required before public release.

---

**Current release:** v0.4.1 Preview

**Project status:** Active development

**Latest verification:** 16/16 automated tests passed

**Current milestone:** Offline demonstration and test-driven repair workflow verified

Built to explore agentic AI, automated software engineering, repository intelligence, test-driven repair and reliable human-in-the-loop AI systems.