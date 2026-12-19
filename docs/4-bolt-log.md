# Deliverable 4 — Working-Code Bolt Log

## Original AI plan

The preserved plan proposed one pure `detect_stalled_package` evaluator over synthetic scan timestamps, package ID and flags, caller-provided evaluation time and optional prior-alert state. It proposed a default 48-hour threshold, frozen result/state dataclasses, a string-valued reason Enum, validation order of evaluation time → threshold → package state → prior-alert state → scan timestamps, then deterministic exclusion precedence. It planned O(n) maximum-scan calculation, no sorting/mutation/clock/state, 34 scenario rows covering all 12 reasons, a pytest matrix, and human validation after execution.

## Human-reviewed corrections and reasons

- Public threshold is `threshold_hours: float = 48.0`; accept finite positive integers/floats but explicitly reject booleans. This matches the approved requested API and makes fractional-hour thresholds possible.
- Empty/whitespace-only package IDs are invalid package state, preventing ambiguous episode ownership.
- A prior-alert timestamp later than evaluation time is `INVALID_ALERT_STATE`, since it cannot be a past recorded alert at the supplied evaluation instant.
- Out-of-order scan ages 10, 60, 55 hours use the newest scan (10 hours old) and return `BELOW_THRESHOLD`; this demonstrates max-by-time rather than last-in-list behavior.
- Retained keyword-only arguments, frozen dataclasses, reason Enum, validation/exclusion precedence, UTC normalization and other approved pure-function constraints.
- No pytest configuration or dependency manifest was added. Pytest was installed temporarily only because it is the requested test runner and was absent; the temporary installation was removed after the run.

## Implementation summary

`src/stalled_package.py` defines the 12-code `ReasonCode` Enum, frozen `PriorAlertState` and `EligibilityResult` data classes, and pure `detect_stalled_package`. It validates evaluation time, threshold, package state, prior-alert ownership/time, and each event timestamp in the approved sequence. Scan timestamps are normalized to UTC; a single pass finds the latest. Exclusions follow delivered → already late → no scan → inconsistent prior state → already alerted → below threshold → eligible. It does not sort or mutate events, read the clock, use hidden state, or call external services.

`tests/test_stalled_package.py` uses fixed synthetic datetimes and covers the planned matrix plus reviewed corrections, including the 10/60/55-hour case. `docs/4-bolt-log.md` records this execution and the pending review.

## Actual validation commands and results

- `py --version`: unavailable; PowerShell reports `py` is not recognized.
- `py -m pytest --version`: unavailable for the same launcher reason.
- `py -m pytest -v`: unavailable for the same launcher reason.
- `python --version`: Python 3.12.3.
- `python -m pytest --version` initially reported `No module named pytest`.
- A temporary project-local pytest 9.2.0 install succeeded after the sandbox blocked the package-index connection; it was removed after testing.
- With the temporary test-runner path: `python -m pytest --version` → pytest 9.2.0.
- With the temporary test-runner path: `python -m pytest -v` → **39 passed in 0.19s**.
- `git diff --check` → passed; Git printed only its LF-to-CRLF working-copy warning for `notes.md`.

The 39 executed cases include parameter variants for invalid thresholds. No assertion failures occurred. The requested `py` invocations could not be run successfully because the launcher is not installed; the equivalent Python 3.12 commands were used.

## Remaining limitations and human validation

The function decides eligibility only. It does not provide durable episode storage, atomic idempotency across concurrent calls, notification delivery, feed-health checks, scheduling, databases, or live integrations. Concurrency behavior across separate calls is outside the pure function’s guarantee. Synthetic tests do not establish production behavior. Independent human review is pending: inspect the function and tests, run the commands in an environment with the `py` launcher if desired, and contribute an additional test case. No human validation is claimed complete.

## Human validation closeout

### Plan–Execute history

AI Plan → Human Review → AI Execute → Human Validate.

- **AI Plan:** The original plan proposed a pure synthetic-event evaluator, fixed validation/exclusion order, 34 scenario rows and a human checkpoint. The plan file remains preserved.
- **Human Review:** User approved the Execute phase and corrected the public threshold to `threshold_hours: float = 48.0`, accepted integers/floats but not booleans, rejected blank package IDs and future prior-alert times, and specified the 10/60/55-hour out-of-order example.
- **AI Execute:** Initial automated run passed 39 pytest cases. The suite included parameterized threshold variants.
- **Human Validate:** The user reports manually adding and reviewing a test combining a valid old scan with a future-dated scan. Expected result: `INVALID_SCAN_TIMESTAMP` and ineligible. The user independently ran the suite and confirmed **40 passed, zero failures**. The human-run command, duration and terminal transcript were not supplied and are not inferred here.

## Remaining prototype limitations

The evaluator makes a deterministic decision only. It has no durable prior-alert store, atomic cross-process idempotency, scheduler, feed-health monitoring, notification delivery or production integrations. Synthetic tests do not validate carrier-feed quality or production false-alert rates. Human confirmation covers the test suite only; broader production validation remains future work.

## Finalization validation outcome

The human-reported 40-test result is recorded above and was not rerun by the assistant. Working-tree `git diff --check` passed with only the known LF-to-CRLF warning. After staging the five requested paths, staged whitespace checks passed for `notes.md`, `src/stalled_package.py`, `tests/test_stalled_package.py`, and `docs/4-bolt-log.md`. The preserved original plan fails `git diff --cached --check` only because of its existing extra blank line at EOF (line 115). The plan was not changed. The staged list is exactly the five requested files. Because the full staged check did not pass and the plan must remain preserved, no commit was created.

## Later finalization

The user then explicitly accepted the plan’s original EOF blank line as a documented formatting exception, confirmed its hash remained unchanged, and requested the same five-file commit. The exception was preserved and recorded in `notes.md`. The final commit was created as `89dbaae66435f05215576138febb08221d056648` (`feat: implement and validate stalled-package eligibility evaluator`). The earlier “no commit was created” statement above records the validation state at that point and was superseded by this later finalization.
