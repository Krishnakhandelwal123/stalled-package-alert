# Deliverable 5 — Mock Correction of Errors (COE)

**AI first draft; fictional only.** This hypothetical future production incident did not occur at Amazon or in the synthetic prototype.

## 1. Summary

A delayed tracking feed made stale scans appear current. Without a production freshness gate, a future service treated the resulting 48-hour gaps as alert-eligible and incorrectly alerted approximately 3,000 customers. Root cause: system and release-readiness gaps.

## 2. Customer impact

Shoppers received false alerts, causing confusion and possible unnecessary support contacts. No support volume is assumed; an alert did not prove stoppage or loss.

## 3. Fictional UTC timeline

| UTC, 2027-02-10 | Event |
|---|---|
| 08:00 | Feed updates become delayed. |
| 09:00 | Incorrect alert batch begins. |
| 09:20 | Monitoring detects unusual alert volume. |
| 09:35 | Evaluation is paused pending feed checks. |
| 10:45 | Feed freshness/completeness verified recovered. |
| 11:00 | Reconciliation ends; controlled evaluation resumes. |

**Illustrative metrics:** MTTD = disruption start (08:00) to detection (09:20): **80 minutes**. For this single incident, the mean is its one-observation value, not historical service performance. Time to mitigate = detection to pause (09:35): **15 minutes**. Recovery took 100 minutes from detection (to 11:00), distinct from mitigation.

## 4. Five Whys

1. Why false alerts? Stale scans crossed threshold while packages could still move.
2. Why did stale data look like silence? No trusted feed-freshness signal was available.
3. Why no guard? Orchestration did not fail closed on stale/unknown health.
4. Why did readiness miss it? Validation covered rules, not delayed-feed integration failures.
5. Why? Release criteria lacked an owner, delayed-feed tests and suppression runbook.

## 5. Corrective actions (proposed)

| Action | Owner role | Due | Measurable completion |
|---|---|---|---|
| Fail closed on stale/unknown feed health. | Feed Platform | 2027-02-17 | Tests show zero evaluations proceed when feed status is stale/unknown. |
| Add durable episode claim, delivery state, retries and reconciliation. | Alert Service | 2027-02-24 | Retry/concurrency tests allow at most one claim per episode; recovery reconciles records. |
| Drill delayed-feed suppression and rollback. | Reliability Engineering | 2027-03-03 | Runbook exercise demonstrates suppression, state re-check and controlled recovery. |

## 6. Lessons learned

Scan age alone cannot separate carrier silence from feed failure. Production readiness needs feed-health gating, fail-closed suppression, current-state rechecks, durable episode idempotency, delivery reconciliation and rollback drills. The approved Python prototype uses supplied synthetic data only; it has no feed gate, scheduler, database or notification path and did not cause this scenario. These safeguards are not implemented.

**Human review:** Confirm the illustrative timeline/metric definitions and action owners/dates before finalizing.

