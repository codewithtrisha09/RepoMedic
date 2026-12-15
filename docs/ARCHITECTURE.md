# RepoMedic — System Architecture

## 1. Design Objective

RepoMedic is a local AI-powered repository debugging
and test-driven repair application designed around
developer control, reliability and resource efficiency.

The system separates probabilistic AI-generated repair
proposals from deterministic validation, human approval
and controlled test execution.

## 2. High-Level Architecture

```mermaid
flowchart LR
    UI[React Workbench] --> API[FastAPI]
    API --> RI[Repository Intelligence]
    RI --> AST[AST and Symbol Index]
    AST --> LG[LangGraph Orchestration]
    LG --> P{Provider}
    P --> G[Google Gemini]
    P --> D[Offline Demo]
    G --> V[Patch Validation]
    D --> V
    V --> H{Human Approval}
    H -->|Approved| T[Trusted Fixture Execution]
    H -->|Rejected| S[Stop]
    T --> R{Test Result}
    R -->|Pass| C[Complete]
    R -->|Fail and budget remains| LG
    API --> DB[(SQLite)]
    LG --> CP[(Checkpoints)]
    T --> DB
```

## 3. Architectural Components

| Component | Responsibility |
|---|---|
| React and TypeScript | Developer workbench and user interaction |
| FastAPI | API routes and task lifecycle management |
| Repository intelligence | Source filtering, indexing and retrieval |
| LangGraph | Proposal generation orchestration |
| Gemini | Root-cause analysis and patch generation |
| Patch validator | Deterministic change validation |
| Execution engine | Approved trusted-fixture testing |
| SQLite | Persistent repositories, tasks and execution records |
| Benchmark harness | Independent synthetic repair evaluation |

## 4. Engineering Decisions

### Why FastAPI?

FastAPI provides typed API contracts, request validation
and automatically generated API documentation.

### Why LangGraph?

LangGraph provides structured proposal orchestration
and checkpoint storage.

The backend manages approval, execution and task lifecycle
operations outside the proposal graph.

### Why AST and keyword retrieval?

Deterministic source analysis is lightweight, explainable
and does not require embedding models or vector databases.

### Why SQLite?

SQLite provides local persistence without requiring
a separate database server.

The current application targets single-process execution.

### Why Gemini?

Cloud-based inference avoids the hardware requirements
of running a local language model.

Model availability and quota remain external dependencies.

### Why human approval?

AI-generated patches may be incorrect or unsafe.
Explicit approval ensures that proposed changes are
reviewed before trusted fixture execution.

### Why disposable workspaces?

Disposable workspaces preserve the original repository
and allow proposed changes to be tested independently.

They are not equivalent to secure operating-system sandboxes.

## 5. Repair Lifecycle

1. Import and index repository source.
2. Retrieve relevant source context.
3. Generate a structured repair proposal.
4. Validate all proposed file changes.
5. Present the unified diff for review.
6. Obtain explicit human approval.
7. Revalidate the approved patch.
8. Execute controlled fixture tests.
9. Record test results and execution events.
10. Generate a revision if tests fail and budget remains.
11. Require fresh approval for the revised proposal.
12. Persist the final outcome.

## 6. Evaluation Architecture

The benchmark harness is separate from the application.

It evaluates three configurations:

- Issue description and function signatures.
- Issue description and complete buggy source.
- Source context with iterative failed-check feedback.

The archived experiment contains 20 synthetic cases,
60 evaluations and 63 recorded generation attempts.

Final success rates were 85%, 90% and 95%, respectively.

These results describe one controlled synthetic trial,
not general production repair accuracy.

See [Benchmark Documentation](../benchmarks/README.md).

## 7. Reliability

- Bounded provider retries.
- Bounded repair attempts.
- Persistent task records.
- Paused-task resumption.
- Timestamped execution history.
- Interrupted execution recovery.
- Historical patch retrieval.

Exact-node native LangGraph interrupt restoration
remains incomplete.

## 8. Architectural Constraints

- Python-focused repository support.
- Maximum five files per patch bundle.
- Automated execution restricted to trusted fixtures.
- Local, unauthenticated application.
- No comprehensive OS-level execution isolation.
- No automatic repository merge or push.
- Production live self-correction remains unverified.

## 9. Design Philosophy

RepoMedic prioritises:

- Developer control over unrestricted autonomy.
- Deterministic verification over model confidence.
- Reproducible evaluation over unsupported accuracy claims.
- Lightweight infrastructure over unnecessary complexity.
- Transparent limitations over production-readiness claims.