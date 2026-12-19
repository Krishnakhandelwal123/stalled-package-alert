# Deliverable 5 — Mock Correction of Errors (COE)

**Fictional scenario only.** This imagined production incident did not occur at Amazon or in the synthetic prototype.

## 1. Summary

Delayed tracking updates created an apparent 48-hour gap. Without a mandatory production health gate, a hypothetical service falsely alerted about 3,000 customers. This was a system/readiness failure, not individual fault.

## 2. Customer impact

Customers received confusing false alerts and might contact support unnecessarily. No support volume is assumed; alerts did not prove stoppage or loss.

## 3. Fictional UTC timeline

| UTC, 2027-02-10 | Event |
|---|---|
| 08:00 | Feed updates become delayed. |
| 09:00 | False alerts begin; customer impact starts. |
| 09:20 | Monitoring detects unusual alert volume. |
| 09:35 | Pause eligibility and dispatch; hold pending alerts, reconcile and verify dispatch has stopped. |
| 10:45 | Feed freshness/completeness verified recovered. |
| 11:00 | Reconciliation complete; controlled evaluation resumes after state checks. |

**Fictional single-incident intervals, not historical mean metrics:** disruption→detection (MTTD observation) **80 min**; impact→detection **20 min**; detection→mitigation **15 min**; impact→mitigation **35 min**; impact→service recovery **120 min**.

## 4. Five Whys

1. Why false alerts? Delayed updates implied silence while packages could move.
2. Why trigger? The service lacked trusted feed-freshness status.
3. Why no guard? Production lacked a mandatory fail-closed gate.
4. Why miss pre-release? Tests omitted delayed-feed end-to-end cases.
5. Why omitted? Readiness criteria lacked owned monitoring, suppression tests and runbook: the systemic root cause.

## 5. Corrective actions (proposed)

| Action | Responsible role | Due | Completion measure |
|---|---|---|---|
| Add proactive feed-health monitoring and fail-closed suppression. | Feed Platform | 2027-02-17 | Stale/unknown exercise triggers monitoring and blocks all evaluations/dispatches. |
| Add conditional episode claims, durable delivery state and retry reconciliation. | Alert Service | 2027-02-24 | Replay/concurrency tests allow at most one claim per episode; held alerts get dispositions. |
| Reconcile package states; correct customer status only when verified. | Customer Operations | 2027-03-03 | Drill accounts for each affected synthetic package; every correction cites authoritative current status. |
| Gate release on delayed-feed suppression and recovery exercise. | Reliability Engineering | 2027-03-10 | Exercise proves suppression, state re-check and controlled recovery. |

## 6. Lessons learned

Scan age cannot distinguish carrier silence from feed failure. Readiness needs feed-health checks, fail-closed suppression, current-state validation, durable episode/delivery state, reconciliation and recovery drills. The Python prototype uses synthetic input only; it has no gate, scheduler, persistence or notification path and did not cause this scenario. No safeguard is implemented.

**Limitations:** Timeline, durations and due dates are illustrative; owners and release criteria need review for any future production context.
