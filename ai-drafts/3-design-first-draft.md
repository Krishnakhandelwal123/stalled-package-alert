# Proactive Stalled-Package Alert — Design Document (AI First Draft)

**Status:** AI proposal for human review. This is a conceptual design; it does not describe confirmed Amazon internal systems. The assignment prototype is limited to a pure Python eligibility function over synthetic events.

## Problem statement

When tracking has no recent scan, an online shopper cannot tell whether the package is delayed or lost. The engineering challenge is detecting *absence*: no new event arrives to announce that the threshold has elapsed. A missing scan is evidence that tracking has not updated; it does not prove the package stopped moving or is lost. The proposed rule evaluates packages with at least 48 elapsed hours since their latest valid scan, excluding packages marked delivered or already late, and suppresses a previously alerted episode.

## Goals and non-goals

**Goals:** Produce a deterministic, explainable eligibility result; apply the inclusive configurable 48-hour default using UTC elapsed time; prevent repeat eligibility for the same episode using supplied state; and make the business rule reusable by different orchestration designs.

**Assignment prototype:** Evaluate synthetic tracking events through a pure Python function, validate inputs, find the latest timestamp in one pass, apply package/episode checks, and return a decision reason. No network or external service is required.

**Conceptual product architecture:** Consider how a future system might identify eligible packages and then communicate a status. This is a design proposal only.

**Non-goals:** Real Amazon or carrier data, live integrations, actual notifications, delivery estimates, ML prediction, production infrastructure, feed monitoring, and durable storage are not implemented here.

## Requirements

The function accepts package ID, tracking events, timezone-aware evaluation time, finite positive threshold (default 48 hours), boolean delivered/already-late flags, and optional prior-alert state containing package ID and episode scan timestamp. It validates in this order: evaluation time, threshold, package state, prior-alert state, then event timestamps. It rejects malformed, future-dated, and timezone-naive timestamps; normalizes valid scan and alert timestamps to UTC; and does not mutate inputs.

It finds the maximum event timestamp in O(n), without sorting or event IDs. No events yields `NO_VALID_SCAN`. A gap below threshold yields `BELOW_THRESHOLD`; at the inclusive boundary or above it may yield `ELIGIBLE`. A scan at evaluation time is valid with age zero and is below any positive threshold. Delivered and already-late packages yield `DELIVERED` and `ALREADY_LATE`. Equal latest-scan and last-alerted timestamps mean the same episode (`ALREADY_ALERTED`); a newer scan begins a new episode. If the alert timestamp is newer than the latest scan, return `INCONSISTENT_ALERT_STATE`. Identical inputs yield identical results; caller supplies prior-alert state, so the function has no hidden state or external dependency.

Reason codes: `NO_VALID_SCAN`, `INVALID_EVALUATION_TIME`, `INVALID_THRESHOLD`, `INVALID_PACKAGE_STATE`, `INVALID_ALERT_STATE`, `INVALID_SCAN_TIMESTAMP`, `INCONSISTENT_ALERT_STATE`, `DELIVERED`, `ALREADY_LATE`, `ALREADY_ALERTED`, `BELOW_THRESHOLD`, `ELIGIBLE`.

## Design alternatives

**Option A — Scheduled polling.** A scheduler periodically selects packages still in transit and evaluates each against its latest known scan and package state. Silence is detected by comparing the scan timestamp with evaluation time. Detection latency is bounded by the poll interval plus processing delay; for example, an hourly poll could add up to roughly one hour after the threshold, an illustrative assumption only. Repeatedly checking unchanged packages creates processing work. Duplicate prevention uses prior-alert episode state and idempotent writes. Delayed feeds can make an old scan look stale, so polling alone cannot establish feed health. A simple scheduler and batch path are relatively easy to reason about, but selection, state storage, retries, and growing batches add operational work.

**Option B — Event-driven processing with delayed evaluation.** Each tracking event updates package state and schedules a check for the latest scan time plus the threshold. Merely reacting when events arrive cannot detect their absence; a durable timer or delayed queue must wake the evaluator even if no event arrives. A newer scan invalidates an older pending check using a version or scan timestamp; when the timer fires, the evaluator compares its scheduled version with current state. Duplicate events and retries require idempotent state updates and scheduling. This can avoid repeatedly scanning unchanged packages and may support larger event volumes, but introduces timer persistence, cancellation/versioning, retries, and recovery complexity. Delayed or missing input feeds remain a risk.

| Criterion | Scheduled polling | Event-driven with delayed check |
|---|---|---|
| Latency | Up to poll interval plus processing (interval illustrative). | Near threshold plus timer/queue delay (not guaranteed). |
| Complexity | Simple trigger; repeated selection and batch operations. | More moving parts: durable timers, versions, retries. |
| Processing cost | Rechecks unchanged eligible population each cycle. | Work mainly on events and due timers; queue/state overhead. |
| Failure handling | Retry batch; avoid losing progress; stale state can recur next poll. | Recover timer backlog; idempotently process redelivery and retries. |
| Scalability | Batch cost grows with selected population. | Can partition event and timer work; greater operational burden. |
| Testability | Easy to test fixed evaluation time and package snapshots. | Function is testable; timer races and recovery need integration tests. |
| Assignment fit | Best conceptual match to bounded, synthetic evaluator. | Excess infrastructure for this assignment prototype. |

## Proposed design (AI recommendation; human review required)

Use scheduled polling as the conceptual orchestration for a first bounded experiment, while implementing only the eligibility function in this assignment. It closely matches the rule “latest scan versus current time,” is straightforward to test with fixed evaluation times, and avoids choosing timer/persistence semantics before there is a validated need. It is not a claim about Amazon architecture or a production-ready design.

The trade-off is repeated work and poll-interval detection delay; a delayed feed may still create false eligibility. In a future system with a very large active population, stricter latency needs, and reliable event delivery plus durable timer operations, event-driven delayed evaluation may become preferable. The eligibility function remains reusable in either design: both orchestrators provide the same validated inputs and consume the same eligibility/reason output. Business rules do not depend on the trigger mechanism.

## Architecture and data flow

```mermaid
flowchart LR
  subgraph Conceptual[Conceptual production option — scheduled polling]
    S[Scheduler] --> P[Select in-transit package state]
    P --> E[Load latest known scan and prior-alert state]
    E --> F[Shared eligibility function]
    F --> D[Decision and reason]
    D -->|future eligible path| N[Notification adapter — not in prototype]
  end
  subgraph Assignment[Implemented assignment boundary]
    X[Synthetic events and package flags] --> I[Eligibility function]
    T[Fixed evaluation time and threshold] --> I
    A[Optional caller-supplied prior-alert state] --> I
    I --> O[Eligibility boolean and reason code]
  end
```

The conceptual scheduler, package selection, persisted state, and notification adapter are not built. The implemented boundary receives synthetic inputs only and returns a decision. It does not schedule work, read a feed, store alerts, or send a message.

**Function contract (conceptual):** Input = package ID; event timestamps; evaluation time; threshold; delivered/already-late flags; optional prior-alert package ID and episode scan time. Output = eligible/ineligible plus one documented reason code. Validate in the approved order; normalize timestamps to UTC; compute the maximum scan in one pass; apply exclusions and episode rules. The function is pure and has no network, persistence, or hidden mutable state.

## Reliability and failure scenarios

| Scenario | Prototype behavior | Future safeguard (not implemented) |
|---|---|---|
| Delayed/incomplete feed | May mark an old latest scan eligible; output only means no scan was recorded. | Feed freshness/completeness checks and operational monitoring. |
| Duplicate/out-of-order events | Single-pass maximum makes order/duplicate timestamps immaterial to latest scan. | Idempotent ingestion and event-quality monitoring. |
| Invalid timestamps | Reject with `INVALID_SCAN_TIMESTAMP`; other invalid inputs use their explicit codes. | Quarantine bad records and monitor source quality. |
| Stale scheduled evaluation | Not applicable: prototype has no scheduler. Function evaluates the supplied snapshot; newer scan changes episode comparison. | Re-read current state or compare schedule version before acting. |
| Missing/inconsistent prior-alert state | Validate package ownership; reject invalid state or return `INCONSISTENT_ALERT_STATE` when alert time is newer than scan. | Durable, package-scoped idempotency state with reconciliation. |
| False eligibility | Synthetic cases cover threshold and exclusions, but cannot model feed health. | Shadow evaluation, measure false-alert rates, tune threshold before launch. |

## Human review — proposed decisions

1. Is scheduled polling acceptable as the conceptual first architecture, given its repeated work and interval-based detection delay?
2. What future population size or latency need would justify evaluating delayed event-driven checks?
3. Before any production design, what source-of-truth and freshness signal should establish that tracking input is sufficiently complete?
4. Should the conceptual eligible path lead to a notification adapter, given customer-channel and duplicate-delivery requirements remain out of scope here?

These are AI-proposed design choices, not approvals or validated operational requirements. Page count has not been verified by rendering.
