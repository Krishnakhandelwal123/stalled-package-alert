# Deliverable 6 — Reflection (AI First Draft)

AI helped me organize the customer problem into user stories, acceptance criteria and a testable function contract. It compared polling with event-driven evaluation, surfaced timestamp and episode edge cases, and generated the Python evaluator and pytest suite. That gave me a useful starting point.

AI also made mistakes I had to catch. The original PR/FAQ draft claimed existing delay notices apply only after a shipment is already late. That was unsupported, so I narrowed the approved wording to public help and kept the missing-scan alert framed as a proposal. The first design diagram omitted eligibility and current-state/episode checks before the notification path; I corrected those branches. The initial tests missed a valid old scan combined with a future-dated scan. I manually added it and reviewed rejection as `INVALID_SCAN_TIMESTAMP`.

I reviewed and accepted scheduled polling as the conceptual first architecture because it is simpler to orchestrate and debug. I also accepted repeated evaluations and polling-interval delay as costs. Event-driven delayed checks may be worthwhile if measured overhead or latency needs justify their timer and recovery complexity. After adding my test, I independently confirmed all 40 tests passed.

I learned that AI can accelerate drafting, but I remain responsible for verifying claims, edge cases and results. Engineering ownership means making trade-offs explicit and being accountable for what the work does—and does not—prove.
