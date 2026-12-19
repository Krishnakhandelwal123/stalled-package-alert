# Deliverable 6 — Reflection

AI helped me organize the customer problem into user stories, acceptance criteria and a testable function contract. It compared polling with event-driven evaluation, surfaced timestamp and episode edge cases, and generated the Python evaluator and pytest suite. That gave me a useful starting point.

AI also made mistakes I had to catch. The original PR/FAQ draft claimed existing delay notices apply only after a shipment is already late. That was unsupported, so I narrowed the approved wording to public help and kept the missing-scan alert framed as a proposal. During the design review, the missing eligibility and current-state/episode decision branches were identified. I reviewed those gaps and requested AI to correct them. The initial tests also missed a valid old scan combined with a future-dated scan. I manually reviewed and added the AI-suggested test for that case, which expects `INVALID_SCAN_TIMESTAMP`.

I reviewed and accepted scheduled polling as the conceptual first architecture because it is simpler to orchestrate and debug. I also accepted repeated evaluations and polling-interval delay as costs. Event-driven delayed checks may be worthwhile if measured overhead or latency needs justify their timer and recovery complexity. After adding the test, I independently confirmed that all 40 tests passed.

I learned that AI can accelerate drafting, but I remain responsible for verifying claims, edge cases and results. Engineering ownership means making trade-offs explicit and being accountable for what the work does—and does not—prove.
