# Phase 5A preview

Adds read-only export of recorded patch proposals by task and patch UUID, including historical proposals. Export does not approve, apply or verify a patch. Adds a download link in the existing UI. Serializes initial proposal generation with other repair mutations within a single application process. This is not a distributed lock.

New tests cover export and mocked quota pause, restart, resume and repair-budget exhaustion. Local build environment: export test passed; graph integration skipped because LangGraph is missing. Full regression run timed out. Frontend build not verified. No live provider calls intentionally made.

Remaining: native graph interrupt restoration, recovery of interrupted running tests, multi-file proposals, secure isolation, detailed provider events, live dashboard repair and live self-correction. Trusted fixtures only; no untrusted execution. Keep previous release as backup.
