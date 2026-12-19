# Proactive Stalled-Package Alert — Mob Elaboration

**Status:** Final human-reviewed document; requirements remain proposed. The prototype evaluates synthetic events and returns eligibility only; it does not send notifications.

## User stories

1. As an online shopper, I want to know when tracking has had no valid scan for at least 48 hours, so that I understand tracking is quiet without assuming my package is lost.
2. As an online shopper, I want delivered or already-late packages excluded, so that I do not get a redundant or misleading stalled status.
3. As an online shopper, I want a previously alerted episode suppressed, so that the same silence does not qualify for repeated notifications.
4. As a support agent, I want a consistent eligibility result and reason from synthetic events, so that I can explain whether tracking silence meets the proposed rule.

## Acceptance criteria

Inputs: package ID, events, evaluation time, threshold (default 48 hours), status flags, optional prior-alert package ID and episode timestamp. No notification is sent.

1. **Validation order:** Validate, in order, evaluation time, threshold, package state, prior-alert state, then event timestamps. Return the first validation reason before eligibility checks.
2. **Evaluation time/threshold:** Evaluation time must be timezone-aware (`INVALID_EVALUATION_TIME`). Threshold must be a finite positive integer or float, excluding booleans (`INVALID_THRESHOLD`).
3. **Package/prior-alert state:** Package ID must not be empty or whitespace-only; flags must be booleans (`INVALID_PACKAGE_STATE`). Prior-alert state must match this package and have a timezone-aware timestamp no later than evaluation time (`INVALID_ALERT_STATE`).
4. **Event times:** Reject malformed, future-dated, or naive event times with `INVALID_SCAN_TIMESTAMP`; do not ignore them. Normalize scan and prior-alert times to UTC, so equivalent offsets yield the same result.
5. **No events:** With no events and no higher-precedence package exclusion, return ineligible `NO_VALID_SCAN`; no elapsed gap can be established.
6. **Threshold boundary:** Count elapsed UTC hours, including weekends/holidays. Under the configured threshold returns `BELOW_THRESHOLD`; meeting or exceeding it is eligible absent exclusions. The default threshold is 48 hours. A scan at evaluation time has age zero and is `BELOW_THRESHOLD` for any positive threshold.
7. **Order/duplicates:** Find the latest scan by single-pass maximum regardless of order; duplicate timestamps do not change the result. No IDs or sorting.
8. **Package exclusions:** After validation, delivered returns `DELIVERED`; otherwise already-late returns `ALREADY_LATE`.
9. **Episode suppression:** Equal normalized latest and last-alerted timestamps return `ALREADY_ALERTED`. A newer scan starts an episode that may qualify after threshold. If prior-alert time is newer than latest scan, return `INCONSISTENT_ALERT_STATE`. Use supplied state only; no hidden state.
10. **Eligible result:** If validation passes, a valid scan exists, no exclusion applies, and elapsed age meets threshold, return `ELIGIBLE`.

**Decision reason codes:** `NO_VALID_SCAN`, `INVALID_EVALUATION_TIME`, `INVALID_THRESHOLD`, `INVALID_PACKAGE_STATE`, `INVALID_ALERT_STATE`, `INVALID_SCAN_TIMESTAMP`, `INCONSISTENT_ALERT_STATE`, `DELIVERED`, `ALREADY_LATE`, `ALREADY_ALERTED`, `BELOW_THRESHOLD`, `ELIGIBLE`.

## Non-functional requirements (proposed, unvalidated)

- **Correctness:** Match acceptance cases in pytest coverage.
- **Determinism:** Identical inputs yield identical results; no hidden state.
- **Complexity:** Process events in one pass, O(n), without sorting.
- **Input safety:** No event mutation; validate inputs with explicit reasons.
- **Dependencies:** No network or external services.
- **Privacy:** Synthetic events/IDs only.
- **Maintainability:** One 48-hour default parameter; documented codes.

## Risks

| Risk / impact | Prototype mitigation | Future production safeguard |
|---|---|---|
| Delayed/incomplete feeds create false eligibility. | Synthetic gaps; say no scan is recorded. | Check feed freshness. |
| Normal gaps cause unnecessary alerts and reduce trust. | Configurable threshold; boundary cases. | Measure false alerts; tune threshold. |
| Missing/stale prior state allows repeats. | Caller-supplied episode; suppression cases. | Durable idempotency and audit. |
| Bad timestamps cause wrong decisions. | Reject invalid times; normalize offsets. | Monitor and quarantine bad timestamps. |
| Silence is mistaken for loss. | Explain missing scan; no estimate. | Review wording before launch. |
| Synthetic cases miss real feed patterns. | Document limits; no accuracy claim. | Shadow-evaluate before launch. |

## Units of work

| Unit | Purpose/output | Dependency | Completion |
|---|---|---|---|
| 1. Contract | Define inputs, outputs, validation and codes. | None. | Document UTC and decision rules. |
| 2. Eligibility function | Pure Python evaluator for validation, eligibility and episode suppression. | Unit 1. | O(n), deterministic, pure; no sorting or mutation. |
| 3. Fixtures/tests | Synthetic pytest coverage. | Units 1–2. | Cover boundaries, offsets, invalid inputs, exclusions, duplicates, episode reset. |
| 4. Decision record | Record decisions and limits. | Units 1–3. | Match contract and PR/FAQ. |

**Working-code bolt:** Units 1–3 form the self-contained increment: contract, eligibility function, and synthetic pytest coverage.

## Human decision summary

I reviewed and accepted AI-proposed explicit reasons, configurable threshold tests, synthetic fixtures, and prior-episode suppression for clarity and bounded scope. I accepted a single-pass maximum because only the latest time affects eligibility. Rejecting bad timestamps prevents silent false triggers; caller-supplied state avoids external storage but depends on accurate caller state. UTC elapsed time applies one weekend/holiday rule. I directed the repeat-notification story and contract → function → tests sequence. Reason codes and validation order make decisions testable.

**Limitations:** Synthetic events cannot establish real feed quality, false-alert rates, or production performance. No live data, notification delivery, estimates, ML, or production infrastructure are included. Threshold and targets remain unvalidated. Page count has not been verified by rendering.
