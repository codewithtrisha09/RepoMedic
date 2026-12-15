# RepoMedic

### AI-Powered Repository Debugging & Test-Driven Repair Agent

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688?logo=fastapi)
![React](https://img.shields.io/badge/Frontend-React-61DAFB?logo=react)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white)
![Gemini](https://img.shields.io/badge/LLM-Google%20Gemini-4285F4)
![LangGraph](https://img.shields.io/badge/Agent-LangGraph-orange)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite)
![Tests](https://img.shields.io/badge/Tests-28%20Passed-brightgreen)
![Skipped](https://img.shields.io/badge/Tests-1%20Skipped-yellow)
![Benchmark](https://img.shields.io/badge/Synthetic%20Benchmark-95%25-blue)
![Version](https://img.shields.io/badge/Version-0.7.1-blueviolet)
![Status](https://img.shields.io/badge/Status-Active%20Development-green)

## Overview

RepoMedic is a full-stack AI-powered software engineering agent designed to investigate, diagnose and repair bugs in Python repositories through repository intelligence, structured language model reasoning, multi-file patch generation and automated test verification.

The system combines deterministic source-code analysis, Google Gemini, LangGraph-based proposal orchestration, human-in-the-loop approval and persistent task management.

Rather than automatically modifying a developer's repository, RepoMedic generates reviewable patches and executes approved changes against trusted synthetic fixtures in disposable workspaces.

The application supports both live Gemini-powered debugging and an offline scripted demonstration mode, allowing the complete repair workflow to be demonstrated without depending on external model availability.

RepoMedic is an independent educational and engineering portfolio project exploring agentic AI, automated software engineering, reliability and developer-controlled automation.

## Project Highlights

| Metric | Result |
|---|---|
| Application regression tests | 28 passed, 0 failed, 1 skipped |
| Manual frontend functional checks | 9/9 passed |
| Supported synthetic repair fixtures | 5 |
| Maximum files per patch bundle | 5 |
| Synthetic benchmark cases | 20 |
| Live comparative evaluations | 60 |
| Recorded benchmark generation attempts | 63 |
| Baseline benchmark success | 85% |
| Source-context benchmark success | 90% |
| Iterative test-feedback benchmark success | 95% |
| Observed improvement over baseline | 10 percentage points |
| Multi-file benchmark repairs using feedback | 4/4 |
| Live AI self-correction | Observed in benchmark harness |
| Current release | v0.7.1 |

The benchmark results represent one controlled synthetic experiment using a standalone evaluation harness, not general production repair accuracy.

## Table of Contents

- [Key Features](#key-features)
- [Developer Workbench](#developer-workbench)
- [System Architecture](#system-architecture)
- [Technology Stack](#technology-stack)
- [Agent Workflow](#agent-workflow)
- [Operating Modes](#operating-modes)
- [Installation and Setup](#installation-and-setup)
- [Quick Start](#quick-start)
- [Multi-File Repair](#multi-file-repair)
- [Patch Export](#patch-export)
- [Offline Self-Correction](#offline-self-correction)
- [Live AI Repair Verification](#live-ai-repair-verification)
- [Benchmark Results](#benchmark-results)
- [Project Structure](#project-structure)
- [REST API Overview](#rest-api-overview)
- [Testing and Verification](#testing-and-verification)
- [Reliability and Persistence](#reliability-and-persistence)
- [Security and Privacy](#security-and-privacy)
- [Current Limitations](#current-limitations)
- [Development Roadmap](#development-roadmap)
- [References and Acknowledgements](#references-and-acknowledgements)

## Key Features

### Repository Intelligence

- Local and public GitHub repository ingestion.
- Filtered repository snapshots.
- Python Abstract Syntax Tree (AST) parsing.
- Function, class and symbol extraction.
- Keyword-based and symbol-aware source-code retrieval.
- Repository indexing and file inspection.
- Sensitive-file and heuristic credential filtering.
- Path traversal and linked-directory protection.

### AI-Powered Debugging

- Google Gemini-powered issue investigation.
- Source-grounded root-cause explanations.
- Structured patch generation.
- Single-file and multi-file repair proposals.
- Support for up to five files per patch bundle.
- Combined unified diff generation.
- Deterministic patch validation.
- Test failure feedback for subsequent proposals.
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
- Generation and test execution duration tracking.

### Patch Export

- Downloadable unified `.patch` files.
- Combined multi-file patch exports.
- Historical patch proposal retrieval.
- Manual developer-controlled patch application.
- Git-compatible diff representation.

## Developer Workbench

Version 0.7.0 introduces a redesigned developer-focused interface with a restrained graphite and blue visual identity.

The frontend is designed around practical software engineering workflows rather than decorative dashboard elements.

### Repair Workspace

- Repository import and indexing.
- Five quick-select synthetic repositories.
- Bug-report submission.
- Live Gemini and offline provider selection.
- Explicit source-code sharing consent.
- Root-cause explanations.
- Human approval and rejection controls.
- Full-width repair details for selected historical tasks.

### Interactive Code Review

- Multi-file diff tabs.
- Original and modified source line numbers.
- Colour-coded additions and deletions.
- Per-file addition and deletion counters.
- Copy file diff controls.
- Downloadable combined patch bundles.
- Collapsible patch identity information.
- Monospace code rendering.

### Execution Results

- Clear repair status indicators.
- Terminal-style test output.
- Test success and failure indicators.
- Test execution duration and exit codes.
- Clipboard controls for test output.
- Persistent timestamped execution history.

### Task History

- Dedicated task history view.
- Search by issue description or task identifier.
- Status-based filtering.
- Live and offline provider labels.
- Historical repair inspection.
- Persistent task records across backend restarts.

### Benchmark Analytics

- Dedicated benchmark results view.
- First-attempt versus final-success comparison chart.
- Comparative evaluation table.
- Multi-file repair statistics.
- Recorded generation request counts.
- Observed recovery and failure analysis.
- Archived experiment identification.

### Interface Design

- Collapsible sidebar navigation.
- Consistent outline icons.
- Restrained blue primary actions.
- Graphite and slate surfaces.
- Meaningful green, amber and red status colours.
- Responsive layout improvements.
- Keyboard focus indicators.
- No additional frontend dependencies introduced during the redesign.

Formal accessibility compliance testing remains outstanding.

## System Architecture

```mermaid
flowchart TD
    A[React TypeScript Workbench] --> B[FastAPI Backend]

    B --> C[Repository Ingestion]
    C --> D[Path and Secret Filtering]
    D --> E[Filtered Repository Snapshot]
    E --> F[AST and Symbol Index]
    F --> G[Relevant Code Retrieval]

    G --> H[LangGraph Proposal Orchestration]
    H --> I{Provider Mode}

    I -->|Live| J[Google Gemini API]
    I -->|Offline| K[Scripted Provider]

    J --> L[Structured Patch Bundle]
    K --> L

    J -->|Temporary Failure| P[Paused Task]
    P -->|Manual Resume| H

    L --> M[Validate All File Changes]
    M --> N[Combined Diff and Patch Identity]

    N --> X[Downloadable Patch]
    N --> O{Trusted Execution Fixture}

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

The diagram represents the application-level architecture.

LangGraph orchestrates proposal generation, while approval, patch application, test execution and task lifecycle management are handled by the backend.

The benchmark harness is a separate evaluation component and does not execute the complete production FastAPI/LangGraph pipeline.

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
| Fixture execution | Controlled Python subprocesses |
| Benchmark evaluation | Restricted AST interpreter |
| Benchmark storage | JSON, JSONL and CSV |
| Version control | Git and GitHub |
| API documentation | FastAPI Swagger UI |

## Agent Workflow

1. Import and inspect a Python repository.
2. Generate a filtered source-code snapshot.
3. Extract functions, classes and relevant symbols.
4. Retrieve source code related to the reported issue.
5. Select the configured live or offline provider.
6. Generate a structured patch proposal.
7. Validate every proposed file change.
8. Generate a combined unified diff and patch identity.
9. Present the root cause and proposed changes.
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

| Feature | Live Gemini | Offline Scripted Demo |
|---|---|---|
| Patch generation | AI-generated | Predefined responses |
| Gemini API key | Required | Not required |
| Internet for inference | Required | Not required |
| Gemini quota consumption | Yes | None |
| Single-file proposals | Supported | Supported |
| Multi-file proposals | Supported | Supported |
| Human approval | Required for execution | Required for execution |
| Test execution | Real pytest execution | Real pytest execution |
| Execution targets | Trusted fixtures | Supported synthetic fixtures |
| Patch export | Supported | Supported |
| Persistent task history | Supported | Supported |
| Independent AI reasoning | Yes | No |

Offline mode demonstrates the application workflow rather than independent AI reasoning.

RepoMedic does not silently replace the live provider with scripted responses when Gemini becomes unavailable.

## Installation and Setup

### Prerequisites

- Python 3.11
- Conda or an equivalent Python environment manager
- Git
- Node.js and npm
- Gemini API key for live mode only

Docker, a dedicated GPU and a locally hosted language model are not required for the current preview.

### 1. Clone the Repository

```powershell
git clone https://github.com/codewithtrisha09/RepoMedic.git
cd RepoMedic
```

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

### 3. Configure Environment Variables

```powershell
Copy-Item .env.example .env
```

For live Gemini mode, configure the `.env` file using the provided example:

```dotenv
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.1-flash-lite
```

The model used during development and benchmarking was `gemini-3.1-flash-lite`.

Model availability, pricing and rate limits may change. Select a model available to your Google AI Studio project.

- [Google AI Studio](https://aistudio.google.com/)
- [Gemini API Pricing](https://ai.google.dev/gemini-api/docs/pricing)
- [Gemini API Rate Limits](https://ai.google.dev/gemini-api/docs/rate-limits)

For offline demonstration mode, Gemini credentials can remain empty.

Use a free-tier project without paid billing enabled if zero-cost operation is required.

Never commit your actual API key.

RepoMedic does not automatically switch to paid APIs.

### 4. Run Backend Tests

Disable external tracing:

```powershell
$env:LANGSMITH_TRACING = "false"
$env:LANGCHAIN_TRACING_V2 = "false"
```

Run the automated regression suite:

```powershell
python -m pytest -v
```

Latest verified result:

```text
28 passed, 1 skipped in 37.24s
```

The skipped test requires Windows symlink creation privileges that were unavailable in the development environment.

### 5. Start the Backend

From the project root:

```powershell
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

### 6. Start the Frontend

Open a second terminal from the project root:

```powershell
cd frontend
npm ci
npm run build
npm run dev
```

Keep both servers running while using RepoMedic.

### Local Services

| Service | Address |
|---|---|
| FastAPI backend | http://127.0.0.1:8000 |
| Interactive API documentation | http://127.0.0.1:8000/docs |
| React developer workbench | http://127.0.0.1:5173 |

The application is intended for local development. Do not expose the unauthenticated backend to untrusted networks.

## Quick Start

### Offline Demonstration

The offline shopping cart demonstration is the recommended way to explore the complete repair workflow without consuming Gemini quota.

1. Start the backend and frontend.
2. Open the RepoMedic workbench.
3. Select the `cart` quick sample.
4. Click **Import & index**.
5. Enter the following bug report:

   `Shopping cart total should multiply price by quantity, not add them.`

6. Select **Offline scripted demo**.
7. Click **Investigate bug**.
8. Review the deliberately incorrect initial patch.
9. Confirm the exact-patch review checkbox.
10. Click **Approve & test**.
11. Inspect the failed tests and revised proposal.
12. Review and approve the corrected patch.
13. Inspect the successful final test results.
14. Download the proposed patch if required.

The task should complete after two approved repair attempts.

### Live Gemini Mode

1. Configure an available Gemini model and API key.
2. Start both application servers.
3. Import and index a supported synthetic repository.
4. Enter a bug description.
5. Select **Live Gemini**.
6. Review the source-code sharing notice.
7. Provide explicit consent.
8. Start the investigation.
9. Review the generated root cause and patch.
10. Approve the patch if appropriate for trusted fixture execution.
11. Inspect the test results and execution history.
12. Download the proposed patch if required.

If Gemini becomes temporarily unavailable, RepoMedic can pause the task.

Use the resume action after provider availability is restored.

### Supported Synthetic Repositories

| Sample | Bug Category | Expected Correction |
|---|---|---|
| Login | Missing dictionary key | Safely handle missing passwords |
| Cart | Incorrect arithmetic | Multiply price by quantity |
| Calculator | Division by zero | Handle zero denominators |
| Inventory | Incorrect boundary condition | Accept equal stock and requested quantity |
| Orders | Multi-file arithmetic errors | Correct subtotal and fee calculations |

Other Python repositories can be inspected and receive patch proposals, but unrestricted local code execution is not supported.

## Multi-File Repair

RepoMedic supports structured patch bundles containing changes to up to five source files.

Each proposed change is validated before execution. Duplicate paths and invalid changes are rejected.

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

The developer workbench allows each affected file to be inspected through individual diff tabs.

The multi-file workflow has been verified using both scripted offline proposals and actual live Gemini-generated proposals.

The original source files remain unchanged after successful execution.

## Patch Export

Developers can download proposed changes directly from the workbench as unified `.patch` files.

Exported patches can contain either single-file or multi-file changes.

After reviewing a downloaded patch, check whether it applies to a compatible Git working tree:

```powershell
git apply --check proposed.patch
```

To apply a reviewed patch manually:

```powershell
git apply proposed.patch
```

Replace `proposed.patch` with the actual downloaded filename.

Always review the complete patch and ensure it targets the intended repository revision.

RepoMedic does not automatically apply exported patches to the original repository or push changes to GitHub.

## Offline Self-Correction

The shopping cart fixture demonstrates the failure-to-revision workflow without external model requests.

### Original Bug

```python
def total(price, quantity):
    return price + quantity
```

### Attempt 1 — Incorrect Scripted Proposal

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

Result: two failed tests, exit code 1.

### Attempt 2 — Revised Scripted Proposal

```diff
 def total(price, quantity):
-    return price + quantity
+    return price * quantity
```

The revised patch requires fresh human approval.

Result: two passed tests, exit code 0.

### Final Outcome

- Two approved repair attempts.
- Real test failure detection.
- Revised patch proposal.
- Fresh human approval.
- Successful final test execution.
- Original source preservation.
- No Gemini API calls.

The proposals are intentionally scripted. The approval mechanism, repair workflow and test execution are real.

## Live AI Repair Verification

The v0.5.0 development milestone verified live Gemini-powered single-file and multi-file repairs through the complete application workflow.

Model: `gemini-3.1-flash-lite`.

| Metric | Shopping Cart | Orders |
|---|---:|---:|
| Files repaired | 1 | 2 |
| Generation duration | 4.69s | 3.08s |
| Test execution duration | 1.27s | 1.05s |
| Tests passed | 2/2 | 2/2 |
| Approved attempts | 1 | 1 |
| Test exit code | 0 | 0 |
| Final status | Complete | Complete |
| Original source preserved | Yes | Yes |

Both demonstrations used actual Gemini-generated patches and real pytest execution.

These are controlled development verification results rather than comprehensive measurements of AI repair accuracy.

Both repairs succeeded on their first approved attempt.

Live AI-driven self-correction was subsequently observed in the separate Phase 6 benchmark harness. Equivalent live recovery through the complete production application remains unverified.

## Benchmark Results

### Experimental Overview

The Phase 6 benchmark evaluated an iterative test-feedback repair strategy across 20 authored synthetic Python bug cases.

The full comparative trial was conducted on 15 December 2026.

| Parameter | Value |
|---|---|
| Model | gemini-3.1-flash-lite |
| Benchmark cases | 20 |
| Multi-file cases | 4 |
| Evaluation configurations | 3 |
| Total evaluations | 60 |
| Recorded generation attempts | 63 |
| Recorded provider errors | 0 |
| Full comparative trials | 1 |

The benchmark dataset is separate from the five application development fixtures.

### Evaluation Configurations

| Configuration | Model Input | Maximum Attempts |
|---|---|---:|
| A — Issue and signatures | Bug report, filenames and function signatures | 1 |
| B — Source context | Bug report and complete buggy source | 1 |
| C — Context and feedback | Source context, previous proposal and failed-check feedback | 3 |

Configuration A is a context-ablation baseline.

Configuration B receives complete buggy source rather than evaluating a retrieval-ranking algorithm.

Configuration C evaluates a standalone approximation of RepoMedic's iterative test-feedback strategy.

### Comparative Results

| Metric | A | B | C |
|---|---:|---:|---:|
| First-attempt passes | 17/20 | 18/20 | 18/20 |
| First-attempt success | 85% | 90% | 90% |
| Final passes | 17/20 | 18/20 | 19/20 |
| Final success | 85% | 90% | **95%** |
| Recorded requests | 20 | 20 | 23 |
| Multi-file passes | 3/4 | 3/4 | 4/4 |
| Final unresolved cases | 3 | 2 | 1 |

### Key Findings

- Source context improved observed success by 5 percentage points over configuration A.
- The iterative strategy improved final success by 10 percentage points over configuration A.
- The iterative strategy improved final success by 5 percentage points over configuration B.
- All four multi-file cases were resolved by configuration C.
- Live AI-driven self-correction was observed on the shipping case.
- No provider errors were recorded during the full trial.

These differences are descriptive observations from one experiment, not evidence of statistical superiority.

### Live Self-Correction Example

The shipping benchmark initially received the following incorrect AI-generated implementation:

```python
def weight(w, r):
    return (w * r) + 10
```

The evaluator reported failed checks:

```python
surcharge(weight(3, 5), 2) == 17
weight(0, 5) == 0
```

Configuration C supplied the failed checks as feedback.

The second AI-generated proposal corrected the implementation:

```python
def weight(w, r):
    return w * r
```

The revised proposal passed the evaluation checks.

This demonstrates live model recovery within the standalone benchmark harness rather than a scripted response.

### Failure Analysis

| Case | Observation |
|---|---|
| Interval | Configuration A returned numeric values instead of a Boolean predicate |
| Eligibility | Configuration A returned numeric values instead of predicates |
| Shipping | Configuration B failed; configuration C recovered on its second attempt |
| Member | All configurations generated loop-based code rejected by the restricted interpreter |

The membership case exposed an evaluator compatibility limitation rather than necessarily an AI reasoning failure.

The original invalid outcomes have been retained to preserve experimental integrity.

### Benchmark Reproduction

From the project root:

```powershell
cd benchmarks
python benchmark.py --dry-run
```

Expected result:

```text
20/20 interpreter checks passed; no API calls
```

To conduct an optional new live experiment:

```powershell
python benchmark.py --env "..\.env" --cases all --out repeat_trial --budget 100
```

Live experiments consume Gemini API quota.

Use a new output directory and preserve the archived experiment results.

### Benchmark Limitations

- Small authored synthetic dataset.
- One full comparative trial.
- Unequal repair-attempt budgets.
- Fixed evaluation mode order.
- Restricted interpreter syntax support.
- Limited evaluation checks.
- Revision feedback and final scoring use the same checks.
- Independent hidden-test generalisation remains unverified.
- Configuration A is not a strong general-purpose coding baseline.
- Configuration C does not execute the complete production application.

The observed 95% result must not be interpreted as general real-world software repair accuracy.

For detailed methodology, latency measurements, raw execution records and reproducibility instructions, see the [Benchmark Documentation](benchmarks/README.md).

### Archived Benchmark Files

- [Experiment metadata](benchmarks/results/benchmark_20/metadata.json)
- [Summary CSV](benchmarks/results/benchmark_20/summary.csv)
- [Summary JSON](benchmarks/results/benchmark_20/summary.json)
- [Raw attempt records](benchmarks/results/benchmark_20/attempts.jsonl)

The archived attempt records contain synthetic benchmark code and evaluation outcomes.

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
├── benchmarks/
│   ├── README.md
│   ├── benchmark.py
│   ├── cases.json
│   ├── verify_dataset.py
│   └── results/
│       └── benchmark_20/
│           ├── attempts.jsonl
│           ├── metadata.json
│           ├── summary.csv
│           └── summary.json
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
├── PHASE2.md
├── PHASE2.1.md
├── PHASE3.md
├── PHASE4.md
├── PHASE4.1.md
├── PHASE5.md
├── PHASE5B.md
├── PHASE5C.md
├── PHASE5D.md
└── README.md
```

### Backend Module Responsibilities

| Module | Responsibility |
|---|---|
| main.py | FastAPI routes and application lifecycle |
| database.py | SQLite persistence and repository retrieval |
| repository.py | Repository ingestion, filtering and AST indexing |
| llm.py | Gemini integration and provider error handling |
| repair.py | Proposal orchestration, patch validation and repair execution |
| schemas.py | Structured request and response validation |

Runtime databases, local configuration, private evidence and repository snapshots are excluded from version control.

The reviewed synthetic benchmark archive is intentionally included.

## REST API Overview

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /repositories | Import a repository |
| GET | /repositories | List imported repositories |
| POST | /repositories/{id}/index | Index repository source |
| GET | /repositories/{id}/files | List indexed files |
| GET | /repositories/{id}/search | Search repository source |
| POST | /repositories/{id}/plans | Generate an investigation plan |
| POST | /repositories/{id}/tasks | Create a debugging task |
| GET | /tasks | List recorded tasks |
| GET | /tasks/{id} | Retrieve task details |
| POST | /tasks/{id}/resume | Resume a paused task |
| GET | /tasks/{id}/patches/{patch_id}/diff | Download a proposed patch |

Refer to the generated Swagger documentation for the exact approval endpoint, request schemas and complete route definitions.

API documentation:

http://127.0.0.1:8000/docs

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

This is a conceptual lifecycle diagram. Some intermediate processing stages represent application operations rather than separately persisted API status values.

## Testing and Verification

### Latest Application Regression Results

The final Phase 7 regression suite was executed on Windows using Python 3.11.

```text
29 tests collected
28 passed
0 failed
1 skipped
Duration: 37.24 seconds
```

The skipped test is:

```text
tests/test_security.py::test_scan_rejects_link_parent
```

Skip reason: Windows symlink creation privilege unavailable.

The skipped test is not counted as a passing security verification.

### Regression Test Coverage

- Repository ingestion and indexing.
- Repair workflow integration.
- Patch approval and rejection.
- Offline demonstration workflows.
- Incorrect-patch revision.
- Provider pause and resume.
- Retry budget enforcement.
- Multi-file patch validation.
- Invalid second-file rejection.
- Duplicate path rejection.
- Function signature preservation.
- Trusted fixture identity validation.
- Patch export.
- Timestamped execution events.
- Interrupted execution recovery.
- Sensitive-file filtering.
- Execution-boundary validation.
- Oversized literal rejection.

### Frontend Verification

| Check | Result |
|---|---|
| TypeScript compilation | Passed |
| Vite production build | Passed |
| Frontend package version | 0.7.0 |
| Final production build duration | 2.42s |
| JavaScript bundle size | 241.12 kB |
| Compressed JavaScript bundle | 75.16 kB |
| CSS bundle size | 10.52 kB |
| Compressed CSS bundle | 3.11 kB |
| Manual frontend functional checks | 9/9 passed |
| Additional frontend dependencies | None |

### Manual Frontend Checks

- Switching between multi-file diff tabs.
- Copying file diffs.
- Copying test output.
- Downloading combined patches.
- Collapsing and expanding the sidebar.
- Searching and filtering task history.
- Checking the layout at 125% browser zoom.
- Restoring the submission form through New repair.
- Completing the offline cart repair workflow with two approvals.

These are manual functional checks rather than an automated browser test suite.

Formal accessibility compliance testing remains outstanding.

### Benchmark Verification

| Check | Result |
|---|---|
| Dataset validation | 20/20 passed |
| Restricted interpreter dry run | 20/20 passed |
| Full comparative evaluations | 60 |
| Recorded generation attempts | 63 |
| Recorded outcomes replayed | 63/63 |
| Dataset checksum | Matched archived metadata |

The benchmark results are separate from the application regression test suite.

## Reliability and Persistence

RepoMedic implements bounded provider retries and persistent task status management.

Temporary provider failures can pause a task rather than trigger indefinite retries.

Existing paused tasks can be resumed through the API or workbench.

Failed repair tests provide feedback for subsequent patch proposals. Repair attempts are bounded, and each revised patch requires explicit human approval.

The application distinguishes model-provider failures from software repair failures.

Previously observed Gemini 503 and 504 errors demonstrated retry and graceful pause behaviour.

### Execution History

RepoMedic records structured execution events associated with repair tasks, including:

- Task generation.
- Patch proposals.
- Affected source files.
- Proposal generation duration.
- Human approval and rejection.
- Test execution results.
- Test exit codes and durations.
- Provider failure information.
- Event timestamps.
- Final task status.

### Restart Recovery

Task records, patch proposals, test results and execution events are stored persistently.

A completed inventory repair was successfully reopened after restarting the backend, with its patch, completed status, test results and timestamped execution events preserved.

Interrupted test executions are marked failed rather than automatically replayed.

Completed task restoration has been verified.

Exact-node native LangGraph interrupt restoration remains incomplete.

Persistence of individual retry events during a live provider outage still requires verification.

The application currently targets single-process local execution.

## Security and Privacy

RepoMedic is designed around explicit developer control and restricted execution.

### Implemented Security Controls

- Filtered repository snapshots.
- Sensitive-file filtering.
- Heuristic credential detection.
- Path traversal checks.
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

## Current Limitations

- Python is the primary supported repository language.
- Patch proposals are bounded to a maximum of five files.
- Automated execution is restricted to controlled synthetic fixtures.
- Secure Docker-based or operating-system-level sandboxing is not implemented.
- Hard memory limits and comprehensive process-tree isolation remain outstanding.
- Secret detection is heuristic.
- One linked-directory security test was skipped due to Windows permissions.
- Native LangGraph interrupt restoration remains incomplete.
- LangGraph orchestrates proposal generation rather than the entire task lifecycle.
- Generation recovery does not guarantee exact-node continuation.
- Live provider retry event persistence requires further verification.
- Production live AI-driven self-correction remains unverified.
- Live self-correction has been observed in the standalone benchmark harness.
- The execution timeline displays recorded events rather than streamed agent reasoning.
- Benchmark results are limited to one synthetic comparative trial.
- Independent hidden-test generalisation remains unverified.
- Full Python syntax highlighting is not implemented.
- Automated browser regression testing remains outstanding.
- Formal accessibility compliance testing remains outstanding.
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

### Phase 6 — Benchmarking and Evaluation

- [x] Authored synthetic benchmark dataset
- [x] Dataset validation
- [x] Automated benchmark runner
- [x] Gemini context-ablation comparison
- [x] Source-context evaluation
- [x] Iterative test-feedback evaluation
- [x] Live self-correction observed in benchmark harness
- [x] Multi-file repair evaluation
- [x] Recorded latency and repair performance
- [x] Failure analysis
- [x] Reproducible benchmark documentation
- [x] Archived raw results

### Phase 7 — Developer Workbench

- [x] Professional developer-tool interface
- [x] Distinctive visual identity
- [x] Dedicated workspace, history and benchmark views
- [x] Improved multi-file diff viewer
- [x] Original and modified source line numbers
- [x] Per-file change counters
- [x] Clipboard and patch export controls
- [x] Searchable task history
- [x] Benchmark comparison charts
- [x] Responsive layout improvements
- [x] Keyboard focus improvements
- [x] Manual frontend functional verification
- [x] Final backend regression verification
- [x] Production frontend build
- [x] v0.7.0 release

### Phase 8 — Portfolio Completion

- [ ] Final architecture documentation
- [ ] Security and threat-model documentation
- [ ] Professional workbench screenshots
- [ ] Demonstration video
- [ ] Final project report
- [ ] Resume and portfolio descriptions
- [ ] Technical interview preparation
- [ ] Licence and attribution review
- [ ] Final portfolio release

### Longer-Term Engineering Improvements

- [ ] Secure execution sandbox
- [ ] Native LangGraph interrupt restoration
- [ ] Stronger multi-process concurrency controls
- [ ] More comprehensive secret detection
- [ ] Broader repository and language support
- [ ] Larger and more challenging benchmark dataset
- [ ] Independent hidden-test evaluation
- [ ] Production live self-correction verification
- [ ] Retrieval-ranking evaluation
- [ ] Automated browser regression testing
- [ ] Formal accessibility testing

Completed implementation milestones may retain outstanding verification and security limitations, as documented above.

## Release History

| Version | Milestone |
|---|---|
| v0.2.1 | AI-powered repair and provider reliability |
| v0.4.0 | Full-stack React dashboard |
| v0.4.1 | Offline demonstration and scripted revision workflow |
| v0.5.0 | Multi-file repair, patch export, security and persistence |
| v0.6.0 | Synthetic benchmarking and comparative evaluation |
| v0.7.0 | Redesigned developer workbench and interactive code review |
| v0.7.1 | Documentation correction and release consistency |

## Development Documentation

- [Phase 2 — Repair Agent](PHASE2.md)
- [Phase 2.1 — Reliability](PHASE2.1.md)
- [Phase 3 — Expanded Repository Support](PHASE3.md)
- [Phase 4 — Full-Stack Dashboard](PHASE4.md)
- [Phase 4.1 — Offline Demonstration](PHASE4.1.md)
- [Phase 5A — Patch Export and Reliability](PHASE5.md)
- [Phase 5B — Multi-File Repair](PHASE5B.md)
- [Phase 5C — Security Hardening](PHASE5C.md)
- [Phase 5D — Execution History and Persistence](PHASE5D.md)
- [Phase 6 — Benchmark Methodology and Results](benchmarks/README.md)

## References and Acknowledgements

RepoMedic draws architectural inspiration from:

- [RepoPilot](https://github.com/harisenthil1/repopilot) — repository intelligence and agentic repair architecture.
- [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent) — lightweight software engineering agent workflows and iterative execution.

### Technical References

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [TypeScript Documentation](https://www.typescriptlang.org/docs/)
- [Google Gemini API Documentation](https://ai.google.dev/gemini-api/docs)
- [LangGraph Documentation](https://docs.langchain.com/oss/python/langgraph/overview)
- [Python AST Documentation](https://docs.python.org/3/library/ast.html)
- [pytest Documentation](https://docs.pytest.org/)
- [SQLite Documentation](https://www.sqlite.org/docs.html)

RepoMedic is intended as an independent educational implementation.

Third-party code reuse is subject to applicable upstream licence terms. A complete attribution and licence review remains necessary before the final portfolio release.

## Author

**Trisha Shetty**

GitHub: [codewithtrisha09](https://github.com/codewithtrisha09)

---

**Current release:** v0.7.1

**Project status:** Active development

**Latest application regression:** 28 passed, 1 skipped, 0 failed

**Manual frontend functional checks:** 9/9 passed

**Synthetic benchmark:** 95% final success for the iterative test-feedback configuration

**Current milestone:** Developer workbench completed

**Next milestone:** Phase 8 — Portfolio completion

Built to explore agentic AI, automated software engineering, repository intelligence, test-driven repair and reliable human-in-the-loop AI systems.