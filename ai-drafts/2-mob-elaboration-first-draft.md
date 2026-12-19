# Deliverable 2 – Mob Elaboration (AI First Draft)

**Project:** Proactive Stalled-Package Alert  
**Status:** First draft for human review; proposed requirements are unvalidated.

## User stories

1. As an online shopper, I want to know when tracking has had no valid scan for at least 48 hours, so that I understand the tracking is quiet without assuming the package is lost.
2. As an online shopper, I want no stalled alert when my package is delivered or already marked late, so that I do not receive a misleading or redundant status.
3. As a customer support agent, I want a consistent eligibility decision from the supplied synthetic events, so that I can understand why a package would or would not qualify for this proposed alert.
4. As a project reviewer, I want the threshold and event-time rules to be configurable and testable, so that I can assess eligibility decisions against synthetic cases.

## Acceptance criteria

For these criteria, “eligible” means the prototype returns an eligibility decision only; it does not send a notification. Proposed interpretations marked **Review** need human review.

1. **No events — Review:** Given a package has no tracking events, when eligibility is evaluated, then it is not eligible and the reason is “no valid scan available.” Confirm this treatment.
2. **Under threshold:** Given the latest valid scan is less than 48 elapsed hours before the evaluation time, when evaluated, then the package is not eligible.
3. **At threshold:** Given the latest valid scan is exactly 48 elapsed hours before evaluation, when evaluated, then the package is eligible if no exclusion applies. This implements “at least 48 hours.”
4. **Over threshold:** Given the latest valid scan is more than 48 elapsed hours before evaluation, when evaluated, then the package is eligible if no exclusion applies.
5. **Out-of-order events:** Given valid events arrive in any input order, when evaluated, then the most recent event timestamp determines the last scan, not the last list item.
6. **Duplicate events:** Given duplicate events are present, when evaluated, then they do not change the last scan or produce additional eligibility results. **Review:** confirm the event identity key (for example, event ID; otherwise exact field match).
7. **Weekend/holiday gap — Review:** Given 48 elapsed hours pass over a weekend or holiday, when evaluated, then the same elapsed-time threshold applies. Confirm that business-hour exclusions are not wanted.
8. **Delivered:** Given the package is marked delivered, when evaluated, then it is not eligible regardless of scan age.
9. **Already late:** Given the package is marked late, when evaluated, then it is not eligible regardless of scan age.
10. **Previously alerted:** Given an alert was already generated for the current stalled episode, when evaluated again, then it is not eligible for another alert in that episode.
11. **Episode boundary — Review:** Given a new valid scan occurs after an alert, when a later 48-hour gap occurs, then it may qualify as a new episode. Confirm whether a new scan resets alert deduplication.
12. **Invalid/future timestamps — Review:** Given an event timestamp is malformed or later than evaluation time, when evaluated, then that event is rejected and cannot establish eligibility. Confirm whether to reject the whole input or ignore only invalid events; proposed default is reject invalid events with a reason.
13. **Time zones:** Given equivalent timestamps use different explicit offsets, when evaluated, then they are normalized to UTC and compared as instants. **Review:** confirm whether timestamps without a time zone are rejected; proposed default is reject them.

## Non-functional requirements (proposed, unvalidated)

- **Correctness:** All documented boundary and exclusion cases return the expected decision in automated tests.
- **Determinism:** Identical inputs, threshold, and evaluation time return identical outputs in 100 repeated test invocations.
- **Duplicate prevention:** Re-evaluation of the same package and stalled episode returns no second alert eligibility once marked alerted.
- **Input validation:** Malformed, timezone-naive, or future timestamps are handled by the explicit validation policy and never silently treated as valid scans.
- **Testability:** The eligibility function accepts synthetic events, threshold, and a fixed evaluation time; tests require no network or external service.
- **Privacy:** Test fixtures contain no real customer identifiers or live order data; use synthetic package IDs only.
- **Maintainability:** Threshold defaults to 48 hours, is supplied as a parameter, and is not duplicated as a hard-coded value across decision logic.

## Risks and mitigations

| Risk and impact | Prototype mitigation | Future production safeguard |
|---|---|---|
| Delayed or incomplete feed may look like a stalled package and cause false alert eligibility. | Synthetic cases cover gaps; result states only that no scan was recorded. | Monitor feed freshness/completeness and validate trigger with carrier data before launch. |
| Normal scan gaps may cause unnecessary alerts and erode trust. | Configurable 48-hour threshold; test threshold boundaries. | Validate threshold by route/carrier and measure false-alert rate. |
| Repeat evaluation may produce repeated alerts. | Track prior alert per package episode in synthetic inputs. | Durable idempotency key and delivery audit trail. |
| Incorrect timestamps may select the wrong scan or trigger too early. | Validate, normalize explicit offsets, and test out-of-order and future-dated events. | Monitor timestamp quality and quarantine anomalous feed records. |
| Customers may read “stalled” as lost or physically stopped. | Eligibility output and wording distinguish missing scan from physical status; no generated estimate. | Usability review and clear customer messaging before any notification feature. |
| Synthetic data may omit real-world event patterns and overstate correctness. | Document test-data limits; test edge cases without claiming production accuracy. | Shadow evaluation and operational validation before deployment. |

## Units of work

| Unit | Purpose and expected output | Dependencies | Completion criteria |
|---|---|---|---|
| 1. Eligibility function (**working-code bolt**) | Python function evaluating alert eligibility from synthetic events, threshold (default 48h), evaluation time, package status, and prior-alert state; returns decision and reason. | Human decisions on timestamp policy, event identity, and episode reset. | Boundary and exclusion behavior is deterministic; function has no I/O; pytest cases cover agreed criteria. |
| 2. Event normalization and validation | Normalize valid timestamps and deduplicate/sort synthetic events; report invalid input. | Unit 1 input contract; timestamp and duplicate-key decisions. | Tests cover offsets, missing zones, malformed/future values, duplicates, and out-of-order events. |
| 3. Eligibility test fixtures | Synthetic scenarios and pytest coverage for positive, negative, and boundary cases. | Agreed behaviors from Units 1–2. | Each acceptance criterion has at least one relevant automated test; no real customer data. |
| 4. Decision documentation | Record function inputs/outputs, assumptions, exclusion reasons, and unresolved decisions. | Units 1–3. | Documentation matches behavior and PR/FAQ scope; review items remain explicit until decided. |

## Unresolved decisions for human review

1. Should no events mean ineligible with a reason, or an input error?
2. Are timestamp-naive events rejected, and should one invalid event reject the whole evaluation or only that event?
3. What identifies duplicate events when no event ID exists?
4. Does every new valid scan reset the per-episode alert lock, allowing a later stalled episode to qualify again?
5. Confirm that 48 hours means elapsed UTC time, including weekends and holidays.
6. What synthetic representation marks “already alerted” and “already late” for the function contract?

**Scope alignment:** This draft covers synthetic-event eligibility only. It excludes live Amazon/carrier data, notification delivery, delivery-estimate generation, machine learning, and production infrastructure. The 48-hour threshold and all proposed non-functional targets remain unvalidated.
