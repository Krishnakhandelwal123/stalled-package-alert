# Proactive Stalled-Package Alert — Design Document

**Status:** Final human-reviewed design using the user’s reviewed decisions. Architecture remains conceptual; no production implementation is claimed.

## 1. Problem statement

When tracking stops updating, shoppers cannot tell whether a package is delayed or lost. The engineering challenge is detecting absence: nothing arrives to announce that the configured time elapsed. A missing scan means tracking is quiet, not that the package stopped moving or is lost. Eligibility uses at least 48 elapsed hours since the latest valid scan, subject to package and episode exclusions.

## 2. Goals and non-goals

**Goals:** Deterministic, explainable eligibility; inclusive configurable 48-hour UTC rule; episode suppression; reusable business rules.

**Planned prototype:** Pure Python function over synthetic events and supplied package/alert state. It validates inputs, finds the latest scan in one pass, and returns eligibility with a reason.

**Conceptual architecture:** A feed-health gate and scheduler may surround the shared evaluator; these components are not implemented.

**Non-goals:** Real Amazon/carrier data, live integrations, notifications, estimates, ML, production infrastructure, persistent timers, durable idempotency, or feed monitoring.

## 3. Requirements and function contract

Inputs: nonblank package ID; event timestamps; aware evaluation time; finite positive non-bool integer/float threshold (48 hours by default); boolean state flags; optional package-scoped prior-alert state with an aware time no later than evaluation. Validate in the approved order: evaluation, threshold, package, prior alert, events. Normalize to UTC; reject malformed, naive, or future times; do not mutate inputs.

Find the maximum scan in one O(n) pass, without sorting or event IDs. After validation, reason precedence is delivered → late → no scan → inconsistent alert state → already alerted → below threshold → eligible; `NO_VALID_SCAN` applies only without a higher-precedence exclusion. Equal UTC episode times suppress (`ALREADY_ALERTED`); a newer scan starts an episode; a prior-alert time later than the latest scan is inconsistent. Identical inputs yield identical outputs; state is caller-supplied, with no hidden state or external services.

Reason codes: `NO_VALID_SCAN`, `INVALID_EVALUATION_TIME`, `INVALID_THRESHOLD`, `INVALID_PACKAGE_STATE`, `INVALID_ALERT_STATE`, `INVALID_SCAN_TIMESTAMP`, `INCONSISTENT_ALERT_STATE`, `DELIVERED`, `ALREADY_LATE`, `ALREADY_ALERTED`, `BELOW_THRESHOLD`, `ELIGIBLE`.

## 4. Alternatives

**A. Scheduled polling.** At each interval, compare current time with latest scans for in-transit packages, detecting silence without an event. Episode state suppresses repeat eligibility; delayed feeds can still make a scan appear stale. Polling is easy to understand and test, but repeats unchanged work and adds interval delay. Future retries must re-read current state before action.

**B. Event-driven with durable delayed checks.** Each tracking event updates state and schedules a durable check for latest scan plus threshold. Incoming events alone cannot detect silence. A newer scan invalidates an old check by changing episode time/version; the timer verifies it before acting. Duplicate events and retries require idempotent updates. This avoids full-population polling but adds timer persistence, versioning/cancellation and backlog recovery.

## 5. Quantitative trade-off (hypothetical only)

Assume 10,000 active packages, full-population polling, constant population and successful regular runs. Hourly polling: 24 evaluations/package/day, so 10,000 × 24 = **240,000/day**. Every 15 minutes: 96/package/day, so 10,000 × 96 = **960,000/day**, four times as many. Scheduling delay after threshold is up to about 60 minutes hourly or 15 minutes at 15-minute intervals. This excludes processing delay, outages and retries. These are illustrative calculations, not Amazon metrics or benchmarks. Event-driven workload depends on incoming events, due/stale checks and retries; no cost reduction is claimed without evidence.

| Criterion | Scheduled polling | Event-driven delayed checks |
|---|---|---|
| Latency / overhead | Interval delay; repeats selection/evaluation. | Timer delay; event, timer, stale-check and retry work. |
| Complexity / recovery | Simpler trigger; batch retries and state re-read. | Durable timers, version checks, idempotent retries and backlog recovery. |
| Scalability / testability | Batch grows with active population; snapshots are easy to test. | Partitionable event/timer work; races and recovery need integration tests. |
| Duplicate prevention | Caller state for eligibility; future atomic claim before delivery. | Idempotent event updates, episode-checked timers and atomic claim. |

## 6. Chosen design and rationale

**AI recommendation, reviewed and accepted by the user:** Use polling conceptually first for simpler orchestration, debugging and fewer operational dependencies. Accepted costs are repeated evaluations and interval delay. No production volume thresholds or Amazon workload statistics are assumed. Reconsider delayed event checks if measured polling overhead or latency needs justify timer complexity.

A conceptual feed-health gate suppresses eligibility processing when feed freshness/completeness is unhealthy or unknown. After an eligible decision, re-read package state and episode; the future atomic claim must be conditional on that current package state and episode. Only a successful claim proceeds to the notification adapter. A successful claim alone does not ensure exactly-once delivery: durable delivery state, retry handling and reconciliation are future safeguards. None are in the prototype. Both architectures reuse the same pure evaluator; the trigger does not change business rules.

## 7. Architecture and data flow

```mermaid
flowchart LR
  subgraph Future[Conceptual scheduled polling — not implemented]
    S[Scheduler] --> P[Current package state]
    P --> H{Feed health acceptable?}
    H -->|No or unknown: suppress| X[Hold; skip eligibility]
    H -->|Yes| E[Shared eligibility evaluator]
    E --> D[Decision and reason]
    D --> Q{Eligible?}
    Q -->|No| Z[Stop]
    Q -->|Yes| R{Current state and episode still valid?}
    R -->|No| Z
    R -->|Yes| C{Atomic episode claim succeeds?}
    C -->|No| Z
    C -->|Yes| N[Future notification adapter]
  end
  subgraph Prototype[Planned prototype boundary]
    I[Synthetic events and package state] --> F[Pure Python evaluator]
    T[Evaluation time and threshold] --> F
    A[Optional prior-alert state] --> F
    F --> O[Eligibility decision and reason code]
  end
```

Future scheduler supplies current state/time; the health gate holds work if feed status is unknown. The planned prototype receives synthetic events, flags, time, threshold and optional prior-alert state, then returns decision/reason. It has no scheduler, gate, persistence, atomic claim, notification, network or external service.

## 8. Reliability risks and mitigations

- **Delayed/incomplete feeds:** A moving package may appear eligible. The function reports the absence of a recent scan in the supplied tracking history. A conceptual health gate suppresses processing if freshness is unhealthy/unknown; production needs validated freshness signals and monitoring.
- **Missing/stale prior-alert state:** Repeated evaluations may qualify. The function cannot repair stale caller state. Future production needs durable, package-scoped idempotency keyed by stalled episode.
- **Concurrent evaluations:** Two calls with identical unalerted state can both return `ELIGIBLE`. The pure function cannot provide exactly-once notification delivery. A future atomic claim must be conditional on current package state and episode and allow at most one claim; delivery also needs durable state, retry handling and reconciliation.
- **Stale work:** Future polling re-reads current state before action. Delayed checks verify their scheduled episode still matches the latest scan. No scheduled work exists in the prototype.
- **Bad/reordered events:** Invalid times are rejected; single-pass maximum makes order and duplicate timestamps immaterial to latest scan. Synthetic cases cannot establish live feed quality or false-alert rates.

## 9. Human-reviewed decisions and limitations

The user reviewed and accepted polling and its latency/repeated-work costs, reconsideration criteria, feed-health gate, separation from delivery, and future atomic episode idempotency. Event-driven remains viable if measured scale/latency justifies reliable timers. Neither architecture is implemented; only the synthetic evaluator is planned. Threshold and safeguards remain unvalidated. Page count and Mermaid rendering have not been verified.
