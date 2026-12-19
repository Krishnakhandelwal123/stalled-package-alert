# Deliverable 4 — Working-Code Bolt Plan (AI First Draft)

**Phase:** Plan only. No source code or tests have been written or executed.

## Objective and scope

Plan one pure Python evaluator that decides whether a package represented by synthetic scan timestamps qualifies under the approved stalled-package rules. It returns a decision and reason; it does not notify, access a feed, persist state, or use a clock. Preserve the approved inclusive 48-hour default, UTC-aware validation order, O(n) latest-scan calculation, delivered/already-late exclusions, episode suppression, explicit reason codes, determinism, caller-supplied alert state, no mutation, and no external services.

## Proposed contract

```text
detect_stalled_package(
    *, package_id: str,
    scan_times: Sequence[datetime],
    evaluated_at: datetime,
    delivered: bool,
    already_late: bool,
    threshold: timedelta = timedelta(hours=48),
    prior_alert: Optional[PriorAlertState] = None,
) -> EligibilityResult
```

`scan_times` contains only scan timestamps because event IDs, carrier fields, and ordering do not affect this rule. This avoids an unnecessary event class; richer event records can be introduced only if later requirements use more fields. `PriorAlertState` is a small frozen dataclass containing package ID and episode scan timestamp. `EligibilityResult` is a frozen dataclass containing `eligible: bool` and `reason: ReasonCode`; `ReasonCode` is a string-valued Enum with the 12 approved codes. Named results prevent callers confusing a bare boolean or tuple position, while the Enum keeps spellings consistent.

Use `datetime`, `timedelta`, `timezone`, `Sequence`, `Optional`, `dataclass`, and `Enum` from the standard library. A `timedelta` threshold expresses duration directly and cannot represent NaN/infinity; non-timedelta values (including numeric NaN/infinity) and durations <= zero return `INVALID_THRESHOLD`. Trade-off: callers must construct a `timedelta`, rather than pass a number of hours. Package ID must be a non-empty string and state flags actual booleans; invalid values map to `INVALID_PACKAGE_STATE`.

## Algorithm and precedence proposal

1. Validate `evaluated_at` is a `datetime` with a usable UTC offset; otherwise `INVALID_EVALUATION_TIME`.
2. Validate threshold is a positive `timedelta`; otherwise `INVALID_THRESHOLD`.
3. Validate non-empty package ID and boolean `delivered`/`already_late`; otherwise `INVALID_PACKAGE_STATE`.
4. If supplied, validate prior-alert package ID matches and its timestamp is an aware `datetime`; otherwise `INVALID_ALERT_STATE`.
5. Validate every scan timestamp is an aware `datetime` no later than evaluation time. Reject the evaluation on the first malformed, naive, or future timestamp with `INVALID_SCAN_TIMESTAMP`. Normalize accepted times to UTC and find the maximum in one pass; do not sort or mutate the input.
6. After all input validation, choose one eligibility reason in this order: `DELIVERED`; `ALREADY_LATE`; `NO_VALID_SCAN`; `INCONSISTENT_ALERT_STATE` if the prior-alert time is newer than the latest scan; `ALREADY_ALERTED` if equal after UTC normalization; `BELOW_THRESHOLD`; otherwise `ELIGIBLE`. Thus delivered wins if both status flags are true, and status exclusions win over missing scan history. This makes simultaneous exclusions deterministic.
7. Compute age as UTC evaluation time minus latest scan. A scan exactly at evaluation time has zero age; a gap exactly equal to threshold qualifies if no higher-precedence condition applies. Weekends/holidays do not pause elapsed time.
8. Return a frozen result; repeated identical inputs produce the same output. Do not read system time or retain hidden state.

The validation order is approved. The post-validation precedence (especially delivered versus late, and status versus no history) is a proposed policy because the approved documents do not define collisions. Please review it before implementation.

## Proposed acceptance/test matrix

All cases below are proposed pytest tests, not implemented or run. Use a fixed evaluation time and synthetic UTC datetimes. `AC` refers to the approved Mob Elaboration criteria.

| # | Test / scenario | Eligible | Expected reason | AC |
|---:|---|:---:|---|---|
| 1 | Empty scan history, in-transit | No | `NO_VALID_SCAN` | No events |
| 2 | Latest scan 47h59m old | No | `BELOW_THRESHOLD` | Below threshold |
| 3 | Latest scan exactly 48h old | Yes | `ELIGIBLE` | Inclusive boundary |
| 4 | Latest scan 49h old | Yes | `ELIGIBLE` | Above threshold |
| 5 | Scan equals evaluation time (age 0) | No | `BELOW_THRESHOLD` | Zero age |
| 6 | 7h-old scan with 6h threshold | Yes | `ELIGIBLE` | Configurable threshold |
| 7 | Out-of-order times; max is 49h old | Yes | `ELIGIBLE` | Single-pass maximum |
| 8 | Duplicate latest timestamps | Yes | `ELIGIBLE` | Duplicate events |
| 9 | 48 elapsed hours cross weekend | Yes | `ELIGIBLE` | UTC elapsed time |
| 10 | 48 elapsed hours cross holiday | Yes | `ELIGIBLE` | UTC elapsed time |
| 11 | Delivered with old scan | No | `DELIVERED` | Delivered exclusion |
| 12 | Already late with old scan | No | `ALREADY_LATE` | Late exclusion |
| 13 | Both status flags true | No | `DELIVERED` | Reason precedence |
| 14 | Delivered and no scan history | No | `DELIVERED` | Status over no scan |
| 15 | Prior episode timestamp equals latest scan | No | `ALREADY_ALERTED` | Duplicate episode |
| 16 | Equal episode instants with different offsets | No | `ALREADY_ALERTED` | UTC normalization |
| 17 | Newer scan after prior alert; new gap is 48h | Yes | `ELIGIBLE` | New episode |
| 18 | Prior-alert timestamp newer than latest scan | No | `INCONSISTENT_ALERT_STATE` | Inconsistent state |
| 19 | Malformed scan value | No | `INVALID_SCAN_TIMESTAMP` | Timestamp validation |
| 20 | Future-dated scan | No | `INVALID_SCAN_TIMESTAMP` | Timestamp validation |
| 21 | Timezone-naive scan | No | `INVALID_SCAN_TIMESTAMP` | Timestamp validation |
| 22 | Same scan instant represented with another offset | Same as UTC case | Same as UTC case | Offset equivalence |
| 23 | Timezone-naive evaluation time | No | `INVALID_EVALUATION_TIME` | Evaluation validation |
| 24 | Zero threshold | No | `INVALID_THRESHOLD` | Threshold validation |
| 25 | Negative threshold | No | `INVALID_THRESHOLD` | Threshold validation |
| 26 | NaN threshold value | No | `INVALID_THRESHOLD` | Finite threshold |
| 27 | Infinite threshold value | No | `INVALID_THRESHOLD` | Finite threshold |
| 28 | Wrong threshold type | No | `INVALID_THRESHOLD` | Threshold validation |
| 29 | Non-boolean package state flag | No | `INVALID_PACKAGE_STATE` | Package validation |
| 30 | Prior-alert package ID differs | No | `INVALID_ALERT_STATE` | Ownership validation |
| 31 | Timezone-naive prior-alert timestamp | No | `INVALID_ALERT_STATE` | Alert validation |
| 32 | Invalid evaluation time and threshold together | No | `INVALID_EVALUATION_TIME` | Validation precedence |
| 33 | Same inputs evaluated repeatedly | Same each run | Same each run | Determinism |
| 34 | Mutable input list before/after call | Same | Same | No mutation |

These 34 scenario rows exercise all 12 approved reason codes; invalid-threshold rows may share a parameterized pytest function. In case 22, compare an offset timestamp against its UTC-equivalent input and assert identical outputs.

## Planned files

- `src/stalled_package.py` — reason Enum, frozen state/result dataclasses, and pure evaluator.
- `tests/test_stalled_package.py` — pytest matrix, including parameterized invalid-threshold cases.
- `pytest.ini` — configure `pythonpath = src` so tests import the module without adding packaging code.
- `requirements-dev.txt` — declare pytest as the required development test runner; application logic remains standard-library only.
- `docs/4-bolt-log.md` — execution log for implementation choices, test runs, outcomes, limitations, and the human review checkpoint.

Current `src/` and `tests/` contain only `.gitkeep`; no implementation/config files will be created until the plan is approved.

## Execution and validation strategy (later phase)

In Windows PowerShell, first inspect the Python launcher and pytest availability:

```powershell
py --version
py -m pytest --version
```

Then implement only after approval, run the planned suite with `py -m pytest -v`, and run `git diff --check`. Do not install anything during planning. Pytest is required by the assignment; if unavailable in execution, document that dependency and inspect the approved environment/install route before installing. Use no services, network calls, database, scheduler, AWS resources, or real customer data.

**Human validation checkpoint:** After implementation, present the function and tests for your review before treating the bolt as complete. You can run the commands yourself and contribute an additional pytest case; record that test and outcome only after it is actually run. No implementation or test execution has occurred in this plan phase.

## Decisions requiring your review

1. Approve the signature and `Sequence[datetime]` representation, or require richer synthetic event records?
2. Approve `timedelta` threshold input and `ReasonCode` Enum plus frozen result/state dataclasses?
3. Approve post-validation precedence: delivered → already late → no scan → inconsistent prior alert → already alerted → below threshold → eligible?
4. Should empty package IDs be `INVALID_PACKAGE_STATE` as proposed?
5. Approve the 34-case coverage plan, `pytest.ini`, and `requirements-dev.txt`?

No human approval is implied. The approved 48-hour rule, UTC validation sequence and reason codes are preserved; the remaining items are proposed choices for review.

