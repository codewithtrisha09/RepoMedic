# RepoMedic

### AI-Powered Repository Debugging & Test-Driven Repair Agent

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688)
![React](https://img.shields.io/badge/Frontend-React-61DAFB)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6)
![Gemini](https://img.shields.io/badge/LLM-Google%20Gemini-4285F4)
![LangGraph](https://img.shields.io/badge/Agent-LangGraph-orange)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57)
![Tests](https://img.shields.io/badge/Tests-28%20Passed-brightgreen)
![Skipped](https://img.shields.io/badge/Tests-1%20Skipped-yellow)
![Version](https://img.shields.io/badge/Version-0.5.0-blueviolet)
![Status](https://img.shields.io/badge/Status-Active%20Development-green)

## Overview

RepoMedic is a full-stack AI-powered software engineering agent designed to investigate, diagnose and repair bugs in Python repositories through repository intelligence, structured language model reasoning, multi-file patch generation and automated test verification.

Unlike conventional coding chatbots, RepoMedic combines large language model capabilities with deterministic source-code analysis, human-in-the-loop approval, persistent task management and bounded test-driven repair workflows.

The application preserves original repository files and requires explicit human approval before applying proposed changes to disposable execution workspaces.

RepoMedic supports both live Google Gemini-powered debugging and an offline scripted demonstration mode, allowing the complete repair workflow to be demonstrated without depending on external model availability.

The current release has successfully demonstrated live single-file and multi-file AI-generated repairs through an interactive React dashboard, with real automated test execution and persistent execution history.

RepoMedic is an independent educational and engineering portfolio project focused on agentic AI, automated software engineering, reliability and developer-controlled automation.

## Key Features

### Repository Intelligence

- Local and public GitHub repository ingestion.
- Filtered repository snapshots.
- Python Abstract Syntax Tree (AST) parsing.
- Function, class and symbol extraction.
- Keyword-based and symbol-aware source-code retrieval.
- Repository indexing and file inspection.
- Sensitive-file and credential filtering.
- Additional path traversal and linked-directory protection.

### AI-Powered Debugging

- Google Gemini-powered issue investigation.
- Source-grounded root-cause explanations.
- Structured patch generation.
- Single-file and multi-file repair proposals.
- Support for up to five files per patch bundle.
- Combined unified diff generation.
- Deterministic patch validation.
- Test failure feedback for subsequent repair proposals.
- Function signature preservation checks for supported fixtures.

### Human-in-the-Loop Repair

- Explicit patch approval and rejection.
- Exact-patch review confirmation.
- Whole-bundle approval for multi-file changes.
- Fresh approval for revised proposals.
- Patch identity and integrity verification.
- Disposable execution workspaces.
- Real pytest execution for trusted synthetic fixtures.
- Original repository preservation.
- No automatic merge, commit or push.

### Agent Reliability

- LangGraph-based proposal orchestration.
- Bounded provider retries.
- Bounded repair attempts.
- SQLite-based task persistence.
- LangGraph checkpoint storage.
- Temporary provider failure handling.
- Paused-task resumption.
- Interrupted execution recovery.
- Persistent timestamped execution history.
- Provider failure event recording.
- Proposal generation and test execution duration tracking.

### Patch Export

- Downloadable unified `.patch` files.
- Combined multi-file patch exports.
- Historical patch proposal retrieval.
- Manual developer-controlled patch application.
- Git-compatible diff representation.

### Interactive Dashboard

- React and TypeScript frontend.
- Repository submission and indexing.
- Five quick-select synthetic repositories.
- Bug-report submission.
- Live and offline provider selection.
- Root-cause explanations.
- Colour-coded code diffs.
- Multi-file patch previews.
- Human approval and rejection controls.
- Downloadable patches.
- Test results and execution history.
- Persistent task history.
- Paused-task resumption.

### Offline Demonstration

- No Gemini API calls required.
- Clearly labelled scripted patch proposals.
- Real automated test execution.
- Intentional first-attempt failure for the shopping cart fixture.
- Revised patch generation.
- Fresh human approval before subsequent execution.
- Demonstration of the complete test-driven repair loop.

## System Architecture

```mermaid
flowchart TD
    A[React TypeScript Dashboard] --> B[FastAPI Backend]

    B --> C[Repository Ingestion]
    C --> D[Path and Secret Filtering]
    D --> E[Filtered Repository Snapshot]
    E --> F[AST and Symbol Index]
    F --> G[Relevant Code Retrieval]

    G --> H[LangGraph Proposal Orchestration]
    H --> I{Provider Mode}

    I -->|Live| J[Google Gemini API]
    I -->|Offline Demo| K[Scripted Provider]

    J --> L[Structured Patch Bundle]
    K --> L

    J -->|Temporary Failure| P[Paused Task]
    P -->|Manual Resume| H

    L --> M[Validate All File Changes]
    M --> N[Combined Diff and Patch Identity]
    N --> O{Trusted Execution Fixture}

    N --> X[Downloadable Patch]

    O -->|No| Q[Proposal Only]
    O -->|Yes| R{Human Approval}

    R -->|Rejected| S[Stop Task]
    R -->|Approved| T[Integrity Revalidation]

    T --> U[Disposable Workspace]
    U --> V[Restricted Test Subprocess]
    V --> W{Tests Passed}

    W -->|Yes| Y[Verified Repair Report]
    W -->|No| Z{Retry Budget Remaining}

    Z -->|Yes| AA[Failure Feedback]
    AA --> H
    Z -->|No| AB[Failure Report]

    B --> AC[(SQLite Task Storage)]
    H --> AD[(Graph Checkpoints)]
    V --> AE[Timestamped Execution Events]
    AE --> AC
```

The diagram represents the application-level architecture. LangGraph orchestrates proposal generation, while approval, patch application, execution and task lifecycle management are handled by the backend.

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
| Patch representation | Unified diff |
| Automated testing | pytest |
| Execution | Controlled Python subprocesses |
| Version control | Git and GitHub |
| API documentation | FastAPI Swagger UI |

## Agent Workflow

1. Import and inspect a Python repository.
2. Generate a filtered source-code snapshot.
3. Extract functions, classes and relevant symbols.
4. Retrieve source code related to the reported issue.
5. Select the configured live or offline provider.
6. Generate a structured single-file or multi-file patch proposal.
7. Validate every proposed file change.
8. Generate a combined unified diff and patch identity.
9. Present the root cause and proposed changes for developer review.
10. Wait for explicit human approval before trusted fixture execution.
11. Revalidate the approved patch at the execution boundary.
12. Apply the complete patch to a disposable workspace.
13. Execute automated tests and capture results.
14. Generate a revised proposal if tests fail and the retry budget permits.
15. Require fresh approval for the revised patch.
16. Persist the final result and timestamped execution history.
17. Allow the developer to export the proposed patch.

The original repository is not automatically modified.

## Operating Modes

RepoMedic provides two distinct operating modes.

| Feature | Live Gemini Mode | Offline Scripted Demo |
|---|---|---|
| Patch generation | Gemini-generated | Predefined scripted responses |
| Gemini API key | Required | Not required |
| Internet for model inference | Required | Not required |
| Gemini API quota consumption | Yes | None |
| Single-file proposals | Supported | Supported |
| Multi-file proposals | Supported | Supported |
| Human approval | Required for execution | Required for execution |
| Test execution | Real pytest execution | Real pytest execution |
| Supported execution targets | Trusted fixtures | Supported synthetic fixtures |
| Patch export | Supported | Supported |
| Persistent task history | Supported | Supported |
| AI benchmark eligibility | Eligible under controlled evaluation | Excluded |

Offline mode demonstrates the application workflow rather than independent AI reasoning.

RepoMedic does not silently replace the live provider with scripted responses when Gemini becomes unavailable.

## Multi-File Repair

RepoMedic supports structured patch bundles containing changes to up to five source files.

Each proposed change is validated before execution. Duplicate file paths and invalid changes are rejected.

The complete bundle is represented as a combined unified diff and associated with a patch identity for human review.

### Example: Order-Processing Repair

The order-processing fixture contains two incorrect calculations across separate modules.

**pricing.py**

```diff
 def subtotal(price, quantity):
-    return price + quantity
+    return price * quantity
```

**orders.py**

```diff
 def final_total(amount, fee):
-    return amount - fee
+    return amount + fee
```

Both changes are included in a single patch proposal and approved together.

The multi-file workflow has been verified using both scripted offline proposals and actual live Gemini-generated proposals.

The original source files remain unchanged after successful execution.

## Patch Export

Developers can download proposed changes directly from the dashboard as unified `.patch` files.

Exported patches can contain either single-file or multi-file changes.

After reviewing a downloaded patch, developers can check whether it applies to a compatible Git working tree:

```powershell
git apply --check proposed.patch
```

To apply a reviewed patch manually:

```powershell
git apply proposed.patch
```

Replace `proposed.patch` with the actual downloaded filename.

Always review the complete patch and ensure it targets the intended repository revision before applying it.

RepoMedic does not automatically apply exported patches to the original repository or push changes to GitHub.

## Offline Self-Correction Demonstration

The shopping cart fixture demonstrates the complete failure-to-revision workflow without external model requests.

### Original Bug

```python
def total(price, quantity):
    return price + quantity
```

The shopping cart incorrectly adds the unit price and quantity.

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

## Live AI Repair Demonstrations

The v0.5.0 development milestone successfully verified live Gemini-powered repairs through the complete dashboard workflow.

The configured model during these demonstrations was `gemini-3.1-flash-lite`.

### Live Single-File Repair

The shopping cart fixture was imported and indexed through the dashboard.

Gemini correctly identified the arithmetic error and generated the following patch:

```diff
 def total(price, quantity):
-    return price + quantity
+    return price * quantity
```

The patch was reviewed, approved and tested successfully.

| Metric | Observed result |
|---|---|
| Provider | Live Gemini |
| Files changed | 1 |
| Generation duration | 4.69 seconds |
| Test execution duration | 1.27 seconds |
| Repair tests | 2/2 passed |
| Approved attempts | 1 |
| Test exit code | 0 |
| Final task status | Complete |
| Original source preservation | Verified |

### Live Multi-File Repair

Gemini investigated the order-processing fixture and generated a combined patch correcting both the subtotal and final-total calculations.

| Metric | Observed result |
|---|---|
| Provider | Live Gemini |
| Files changed | 2 |
| Generation duration | 3.08 seconds |
| Test execution duration | 1.05 seconds |
| Repair tests | 2/2 passed |
| Approved attempts | 1 |
| Test exit code | 0 |
| Final task status | Complete |
| Original source preservation | Verified |

### Live Verification Summary

| Metric | Shopping Cart | Orders |
|---|---:|---:|
| Files repaired | 1 | 2 |
| Generation duration | 4.69s | 3.08s |
| Test execution duration | 1.27s | 1.05s |
| Tests passed | 2/2 | 2/2 |
| Approved attempts | 1 | 1 |
| Final status | Complete | Complete |

Both demonstrations used actual Gemini-generated patches and real test execution.

These are controlled development verification results, not comprehensive measurements of AI repair accuracy or generalisation.

Both repairs succeeded on their first approved attempt. Independent live AI-driven self-correction has therefore not yet been observed.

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
│   ├── inventory/
│   └── orders/
│       ├── pricing.py
│       └── orders.py
│
├── tests/
│   ├── test_agent_integration.py
│   ├── test_dashboard.py
│   ├── test_demo.py
│   ├── test_events.py
│   ├── test_foundation.py
│   ├── test_multifile.py
│   ├── test_phase3.py
│   ├── test_phase5.py
│   ├── test_reliability.py
│   ├── test_repair.py
│   └── test_security.py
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

The project also includes development notes for the Phase 5 implementation milestones.

### Backend Module Responsibilities

| Module | Responsibility |
|---|---|
| main.py | FastAPI routes and application lifecycle |
| database.py | SQLite persistence and repository retrieval |
| repository.py | Repository ingestion, filtering and AST indexing |
| llm.py | Gemini integration, provider retries and error handling |
| repair.py | Proposal orchestration, patch validation and repair execution |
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

The live repair demonstrations for v0.5.0 used `gemini-3.1-flash-lite`. Model availability, pricing and rate limits may change.

Check the current provider documentation before selecting a model:

- [Google AI Studio](https://aistudio.google.com/)
- [Gemini API Pricing](https://ai.google.dev/gemini-api/docs/pricing)
- [Gemini API Rate Limits](https://ai.google.dev/gemini-api/docs/rate-limits)

Use a free-tier project without paid billing enabled if zero-cost operation is required.

Never commit your actual API key.

RepoMedic does not automatically switch to paid APIs.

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

The latest verified regression result was:

```text
28 passed, 1 skipped in 33.39s
```

The skipped test concerns linked-directory protection and requires symlink creation privileges unavailable in the tested Windows environment.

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

6. Select **Offline scripted demo**.
7. Click **Investigate bug**.
8. Review the deliberately incorrect initial patch.
9. Confirm the exact-patch review checkbox.
10. Click **Approve & test**.
11. Inspect the failed test results and revised proposal.
12. Review and approve the corrected patch.
13. Inspect the successful final test results and recorded history.
14. Download the proposed patch if required.

The task should complete after two approved repair attempts.

## Quick Start — Live Gemini Mode

1. Configure an available Gemini model and API key.
2. Start both application servers.
3. Import and index a supported synthetic repository.
4. Enter a bug description.
5. Select **Live Gemini**.
6. Review the source-code sharing notice and provide explicit consent.
7. Start the investigation.
8. Review the generated root-cause explanation and patch.
9. Approve the patch if it is appropriate for trusted fixture execution.
10. Inspect the test results and recorded execution history.
11. Download the proposed patch if required.

If Gemini becomes temporarily unavailable, RepoMedic can pause the task.

Use the resume action after provider availability is restored. Do not repeatedly resume tasks during persistent provider outages.

## Quick Start — Multi-File Repair

1. Select the **orders** quick sample.
2. Import and index the repository.
3. Enter the following bug report:

   `The order-processing system produces incorrect totals. The subtotal should multiply the unit price by the quantity, and the final total should include the additional fee. Fix both calculations while preserving the existing function signatures.`

4. Select Live Gemini or Offline scripted demo.
5. Start the investigation.
6. Review the combined patch for `pricing.py` and `orders.py`.
7. Approve the complete patch bundle.
8. Inspect the automated test results.
9. Download the combined unified diff.

Both original source files should remain unchanged.

## Sample Bug Repositories

| Sample | Bug Category | Expected Correction |
|---|---|---|
| Login | Missing dictionary key | Safely handle missing passwords |
| Shopping cart | Incorrect arithmetic | Multiply price by quantity |
| Calculator | Division by zero | Handle zero denominators |
| Inventory | Incorrect boundary condition | Accept equal available and requested stock |
| Orders | Multi-file arithmetic errors | Correct subtotal and fee calculations |

These intentionally buggy repositories provide controlled environments for testing the repair workflow.

Other Python repositories can be inspected and receive patch proposals, but unrestricted local code execution is not supported.

## REST API Overview

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /health | Backend health check |
| POST | /repositories | Import a repository |
| GET | /repositories | List imported repositories |
| POST | /repositories/{id}/index | Index repository source |
| GET | /repositories/{id}/files | List indexed files |
| GET | /repositories/{id}/search | Search repository source |
| POST | /repositories/{id}/plans | Generate an investigation plan |
| POST | /repositories/{id}/tasks | Create a debugging task |
| GET | /tasks | List recorded tasks |
| GET | /tasks/{id} | Retrieve task details |
| POST | /tasks/{id}/approval | Approve or reject a proposed patch |
| POST | /tasks/{id}/resume | Resume a paused task |
| GET | /tasks/{id}/patches/{patch_id}/diff | Download a proposed patch |

Refer to the generated Swagger documentation for exact request and response schemas.

## Task Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Generating

    Generating --> Paused: Temporary provider failure
    Paused --> Generating: Manual resume

    Generating --> ProposalOnly: Execution restricted
    Generating --> AwaitingApproval: Valid patch bundle
    Generating --> Failed: Unrecoverable error

    AwaitingApproval --> Testing: Human approval
    AwaitingApproval --> Rejected: Human rejection

    Testing --> Complete: Tests pass
    Testing --> Generating: Tests fail and retry remains
    Testing --> Failed: Retry budget exhausted
    Testing --> Failed: Interrupted execution recovery

    Complete --> [*]
    Failed --> [*]
    Rejected --> [*]
    ProposalOnly --> [*]
```

This is a conceptual lifecycle diagram. Some intermediate processing stages are application operations rather than separately persisted API status values.

## Execution History and Observability

RepoMedic records structured execution events associated with each repair task.

Recorded information includes:

- Task generation events.
- Patch proposal events.
- Affected source files.
- Proposal generation duration.
- Human approval and rejection.
- Test execution results.
- Test exit codes and durations.
- Provider failure information.
- Event timestamps.
- Final task status.

### Example Live Execution History

The following events were recorded during the successful live shopping cart repair on 15 December 2026.

| Event | Recorded Time |
|---|---|
| Task generation started | 12:54:22 PM |
| Patch proposed | 12:54:31 PM |
| Generation duration recorded | 4.69 seconds |
| Human approval accepted | 12:54:59 PM |
| Tests completed | 12:55:00 PM |

The recorded generation duration measures the relevant generation operation rather than necessarily representing the complete wall-clock time between task creation and proposal availability.

### Persistence and Restart Recovery

Task records, patch proposals, test results and execution events are stored persistently.

A completed inventory repair was successfully reopened after restarting the backend, with its patch, completed status, test results and all five timestamped execution events preserved.

Interrupted test executions are marked failed rather than automatically replayed.

Completed task restoration has been verified. Exact-node native LangGraph interrupt restoration remains incomplete.

## Verification Results

The following results were observed during local development on Windows using Python 3.11.

### Application Regression Tests

| Release | Passed | Skipped |
|---|---:|---:|
| Phase 1 — Foundation | 2 | 0 |
| Phase 2 — Repair agent | 4 | 0 |
| Phase 2.1 — Reliability | 6 | 0 |
| Phase 3 — Expanded repository support | 12 | 0 |
| Phase 4 — Dashboard | 13 | 0 |
| Phase 4.1 — Offline demonstration | 16 | 0 |
| Phase 5A — Patch export and reliability | 18 | 0 |
| Phase 5B — Multi-file repair | 22 | 0 |
| Phase 5C — Security hardening | 26 | 1 |
| Phase 5D — Execution history and persistence | 28 | 1 |

Latest verified regression result:

```text
28 passed, 1 skipped in 33.39s
```

The skipped test is `test_scan_rejects_link_parent`.

Skip reason: `Symlink privilege unavailable`.

The skipped test is not counted as a passing security verification.

### Frontend Verification

| Verification | Observed Result |
|---|---|
| TypeScript compilation | Passed |
| Vite production build | Passed |
| Latest frontend build duration | 1.78 seconds |
| Dashboard rendering | Verified |
| Dashboard-to-backend connectivity | Verified |
| Repository import and indexing through UI | Verified |
| Offline repair through dashboard | Verified |
| Live single-file repair through dashboard | Verified |
| Live multi-file repair through dashboard | Verified |
| Revised patch approval through UI | Verified |
| Patch download through dashboard | Verified |
| Completed task restoration after restart | Verified |

### Offline Demonstration Results

| Fixture | Approved Attempts | Final Tests | Execution Duration |
|---|---:|---:|---:|
| Shopping cart | 2 | 2/2 passed | 0.70s |
| Calculator | 1 | 2/2 passed | 0.92s |
| Orders | 1 | 2/2 passed | 1.53s |
| Inventory | 1 | 2/2 passed | 1.41s |

The shopping cart demonstration intentionally failed its first two tests before receiving a corrected scripted proposal.

The listed durations represent final test execution measurements from individual development runs.

### Live AI Verification

| Fixture | Release | Files Repaired | Attempts | Tests Passed |
|---|---|---:|---:|---:|
| Login | v0.2.1 | 1 | 1 | 4/4 |
| Shopping cart | v0.5.0 | 1 | 1 | 2/2 |
| Orders | v0.5.0 | 2 | 1 | 2/2 |

All three listed live repair demonstrations completed successfully.

These selected development demonstrations do not constitute a statistically meaningful repair success rate.

### Reliability Verification

- Mocked self-correction integration test passed.
- Application restart recovery test passed.
- Trusted fixture identity validation passed.
- Function signature protection test passed.
- Unsupported offline fixture rejection passed.
- Offline demonstration API integration test passed.
- Multi-file bundle validation passed.
- Invalid second-file rejection passed.
- Duplicate patch path rejection passed.
- Multi-file API integration passed.
- Patch export API test passed.
- Mocked quota recovery and retry budget test passed.
- Timestamp event test passed.
- Interrupted execution recovery test passed.
- Live provider retry and graceful pause behaviour previously observed.

## Reliability and Error Handling

RepoMedic implements bounded provider retries and persistent task status management.

Temporary provider failures can pause a task rather than trigger indefinite retries.

Existing paused tasks can be resumed through the API or dashboard.

Failed repair tests provide feedback for subsequent patch proposals. Repair attempts are bounded, and each revised patch requires explicit human approval.

The application distinguishes between model-provider failures and software repair failures.

Previously observed Gemini 503 and 504 errors demonstrated the retry and graceful pause behaviour. Subsequent live requests successfully generated single-file and multi-file repairs.

Detailed provider failure event recording has been implemented. Persistence of individual retry events under an actual live provider outage still requires verification.

The application currently targets single-process local execution.

## Security and Privacy

RepoMedic is designed around explicit developer control and restricted execution.

### Implemented Security Controls

- Filtered repository snapshots.
- Sensitive-file filtering.
- Heuristic credential detection.
- Additional path traversal checks.
- Linked-directory and junction checks.
- Deterministic patch path validation.
- Source-snippet validation.
- Function signature protection for supported fixtures.
- Duplicate file rejection in patch bundles.
- Whole-bundle validation.
- Patch identity and integrity verification.
- Execution-boundary code revalidation.
- Trusted fixture identity validation.
- Explicit human approval before execution.
- Fresh approval for revised proposals.
- Restricted executable AST complexity.
- Oversized numeric literal rejection.
- Application-controlled fixture tests.
- Disposable execution workspaces.
- Subprocess execution timeout.
- Bounded subprocess output capture.
- Restricted subprocess environment.
- Backend-only API credential storage.
- Runtime database and evidence exclusion from Git.
- Original source preservation.
- No automatic repository merge or push.

### Execution Security Boundary

Disposable workspaces and ordinary subprocess execution are not secure sandboxes.

Automated execution is restricted to controlled synthetic fixtures.

Other repositories receive patch proposals without unrestricted local execution.

The current implementation does not provide comprehensive operating-system isolation, network isolation, hard memory quotas or guaranteed process-tree containment.

Do not execute untrusted repository code using the current preview.

### Privacy Boundary

Secret filtering is heuristic and cannot guarantee the absence of sensitive information.

Review repository source code and bug descriptions before consenting to live model requests.

Free-tier Gemini may process submitted code and prompts under Google's applicable data-use policy.

Do not submit private repositories, credentials, passwords, API keys or sensitive source code.

### Deployment Boundary

The backend is intended for local development.

It is not authenticated for public or multi-user deployment.

Do not expose the application to untrusted networks.

## Resource-Aware Architecture

RepoMedic is designed to run on resource-constrained development hardware.

The application has been developed and tested on a Windows laptop with approximately 8 GB RAM and an Intel Core i3-1005G1 processor.

The architecture prioritises:

- Cloud-based model inference instead of local LLM execution.
- SQLite instead of a separate database server.
- Deterministic AST and keyword retrieval instead of a vector database.
- Lightweight frontend dependencies.
- Small synthetic repositories.
- Bounded model and repair attempts.
- Controlled subprocess execution.
- Local execution history and checkpoint storage.

No paid hosting, cloud GPU, paid vector database or OpenAI API is required for the current architecture.

External model usage remains subject to the configured provider's pricing and quota policies.

## Evaluation Strategy

## Benchmark Results

RepoMedic's iterative test-feedback strategy was evaluated using Gemini 3.1 Flash-Lite across 20 synthetic Python bug cases, including four multi-file cases.

### Comparative Evaluation

| Configuration | First-Attempt Success | Final Success |
|---|---:|---:|
| Gemini — issue and signatures | 85% | 85% |
| Gemini with source context | 90% | 90% |
| Iterative test-feedback strategy | 90% | 95% |

### Key Findings

- 20 synthetic benchmark cases.
- 60 live comparative evaluations.
- 63 recorded generation attempts.
- 10 percentage-point improvement over the context-free baseline.
- All four multi-file cases resolved by the iterative strategy.
- Successful live AI-driven self-correction on the shipping fixture.
- No provider errors recorded during the full trial.

The results represent one controlled synthetic experiment using a standalone benchmark harness, not the complete production RepoMedic pipeline. The iterative configuration had a larger repair-attempt budget.

One unresolved case exposed a restricted-interpreter syntax limitation. General repair accuracy, hidden-test generalisation and statistical superiority have not been established.

For detailed methodology, latency measurements, raw results, failure analysis and reproducibility instructions, see the [Benchmark Documentation](benchmarks/README.md).

### Planned Evaluation Configurations

| Configuration | Description |
|---|---|
| Baseline A | Gemini without repository retrieval |
| Baseline B | Gemini with relevant source-code retrieval |
| Baseline C | Gemini with repository context and test verification |
| RepoMedic | Full repair workflow with bounded test-driven revision |

The benchmark will use comparable bug reports, model configurations and evaluation criteria.

### Planned Evaluation Metrics

- Root-cause accuracy.
- Patch validity.
- Verified resolution rate.
- First-attempt success rate.
- Regression rate.
- Average repair attempts.
- Self-correction effectiveness.
- Multi-file repair success rate.
- Generation latency.
- Test execution latency.
- Provider failure rate.
- Execution trace completeness.
- Token consumption where available.

Offline scripted demonstrations and mocked provider tests will be excluded from live AI benchmark scores.

Development fixtures used during implementation will be distinguished from held-out evaluation cases.

No comprehensive benchmark results are claimed in the current release.

## Current Limitations

- Python is the primary supported repository language.
- Patch proposals are bounded to a maximum of five files.
- Automated execution is restricted to controlled synthetic fixtures.
- Secure Docker-based or operating-system-level sandboxing is not implemented.
- Hard memory limits and comprehensive process-tree isolation remain outstanding.
- Secret detection is heuristic.
- One linked-directory security test was skipped due to Windows permissions.
- Native LangGraph interrupt restoration remains incomplete.
- LangGraph currently orchestrates proposal generation rather than the entire task lifecycle.
- Generation recovery can invoke the graph again rather than guarantee exact-node continuation.
- Live provider retry event persistence requires further verification.
- Independent live AI-driven self-correction has not yet been observed.
- The execution timeline displays recorded events rather than streamed agent reasoning.
- Comprehensive benchmark evaluation remains pending.
- The frontend is functional but final visual and accessibility refinements remain planned.
- Python dependency ranges are not a fully reproducible lockfile.
- The application is a local development preview, not a production-ready multi-user service.

## Development Roadmap

### Completed Implementation Milestones

- [x] Phase 0 — Reference architecture study
- [x] Phase 1 — Repository intelligence and backend foundation
- [x] Phase 2 — AI-powered repair and human approval
- [x] Phase 2.1 — Provider reliability and checkpoint storage
- [x] Phase 3 — Expanded fixtures and reliability integration tests
- [x] Phase 4 — React and TypeScript dashboard
- [x] Phase 4.1 — Offline demonstration and test-driven repair workflow
- [x] Phase 5A — Patch export and retry reliability
- [x] Phase 5B — Multi-file repair
- [x] Phase 5C — Security hardening within tested scope
- [x] Phase 5D — Execution history and task persistence
- [x] Phase 5E — Core live single-file and multi-file repair verification

Completed milestones may retain outstanding verification or security limitations, as documented above.

### Phase 6 — Benchmarking and Evaluation

- [ ] Diverse Python bug benchmark dataset
- [ ] Held-out evaluation cases
- [ ] Baseline Gemini comparison
- [ ] Repository retrieval evaluation
- [ ] Test-driven repair evaluation
- [ ] Live AI-driven self-correction evaluation
- [ ] Multi-file repair evaluation
- [ ] Measured latency and repair performance
- [ ] Failure analysis
- [ ] Reproducible benchmark report

### Phase 7 — Frontend Refinement

- [ ] Premium developer-tool interface
- [ ] Improved multi-file diff viewer
- [ ] Enhanced execution timeline
- [ ] Improved repository management interface
- [ ] Responsive laptop and desktop layouts
- [ ] Loading and error-state improvements
- [ ] Accessibility and usability refinements

### Phase 8 — Portfolio Completion

- [ ] Final architecture documentation
- [ ] Security and threat-model documentation
- [ ] Dashboard screenshots
- [ ] Demonstration video
- [ ] Benchmark visualisations
- [ ] Final project report
- [ ] Licence and attribution review
- [ ] Final portfolio release

### Longer-Term Engineering Improvements

- [ ] Secure execution sandbox
- [ ] Native LangGraph interrupt restoration
- [ ] Stronger multi-process concurrency controls
- [ ] More comprehensive secret detection
- [ ] Broader repository and language support
- [ ] Additional patch validation strategies

## Development Documentation

- [Phase 1 — Foundation](PHASE1.md)
- [Phase 2 — Repair Agent](PHASE2.md)
- [Phase 2.1 — Reliability](PHASE2.1.md)
- [Phase 3 — Security and Expanded Repository Support](PHASE3.md)
- [Phase 4 — Full-Stack Dashboard](PHASE4.md)
- [Phase 4.1 — Offline Demonstration](PHASE4.1.md)

Additional Phase 5 development notes document the implementation and verification of patch export, multi-file repair, security hardening and persistent execution history.

## References and Acknowledgements

RepoMedic draws architectural inspiration from:

- [RepoPilot](https://github.com/harisenthil1/repopilot) — repository intelligence and agentic repair architecture.
- [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent) — lightweight software engineering agent workflows and iterative execution.

RepoMedic is intended as an independent educational implementation.

Third-party code reuse is subject to applicable upstream licence terms. A complete attribution and licence review is required before the final public portfolio release.

---

**Current release:** v0.5.0 Preview

**Project status:** Active development

**Latest regression verification:** 28 passed, 1 skipped, 0 failed

**Current milestone:** Live single-file and multi-file AI repair workflows verified

**Next milestone:** Benchmarking and evaluation

Built to explore agentic AI, automated software engineering, repository intelligence, test-driven repair and reliable human-in-the-loop AI systems.