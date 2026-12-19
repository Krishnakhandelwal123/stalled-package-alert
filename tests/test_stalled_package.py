from datetime import datetime, timedelta, timezone

import pytest

from src.stalled_package import (
    EligibilityResult,
    PriorAlertState,
    ReasonCode,
    detect_stalled_package,
)


EVALUATED_AT = datetime(2025, 1, 13, 12, 0, tzinfo=timezone.utc)
PACKAGE_ID = "synthetic-package-001"


def scan_ago(hours: float) -> datetime:
    return EVALUATED_AT - timedelta(hours=hours)


def evaluate(scan_times=(), **overrides) -> EligibilityResult:
    arguments = {
        "package_id": PACKAGE_ID,
        "scan_times": scan_times,
        "evaluated_at": EVALUATED_AT,
        "delivered": False,
        "already_late": False,
    }
    arguments.update(overrides)
    return detect_stalled_package(**arguments)


def test_no_tracking_events_returns_no_valid_scan():
    assert evaluate() == EligibilityResult(False, ReasonCode.NO_VALID_SCAN)


def test_scan_below_threshold_returns_below_threshold():
    assert evaluate([scan_ago(47 + 59 / 60)]) == EligibilityResult(
        False, ReasonCode.BELOW_THRESHOLD
    )


def test_scan_exactly_48_hours_old_is_eligible():
    assert evaluate([scan_ago(48)]) == EligibilityResult(True, ReasonCode.ELIGIBLE)


def test_scan_more_than_48_hours_old_is_eligible():
    assert evaluate([scan_ago(49)]) == EligibilityResult(True, ReasonCode.ELIGIBLE)


def test_scan_at_evaluation_time_has_zero_age():
    assert evaluate([EVALUATED_AT]) == EligibilityResult(False, ReasonCode.BELOW_THRESHOLD)


def test_configurable_threshold_hours_is_used():
    assert evaluate([scan_ago(7)], threshold_hours=6) == EligibilityResult(
        True, ReasonCode.ELIGIBLE
    )


def test_out_of_order_10_60_55_hour_scans_use_latest_and_are_below_threshold():
    scans = [scan_ago(10), scan_ago(60), scan_ago(55)]
    assert evaluate(scans) == EligibilityResult(False, ReasonCode.BELOW_THRESHOLD)


def test_duplicate_scan_timestamps_do_not_change_result():
    scan = scan_ago(49)
    assert evaluate([scan, scan, scan]) == EligibilityResult(True, ReasonCode.ELIGIBLE)


def test_elapsed_threshold_crossing_weekend_is_inclusive():
    monday_noon = datetime(2025, 1, 13, 12, tzinfo=timezone.utc)
    saturday_noon = monday_noon - timedelta(hours=48)
    assert evaluate([saturday_noon], evaluated_at=monday_noon) == EligibilityResult(
        True, ReasonCode.ELIGIBLE
    )


def test_elapsed_threshold_crossing_holiday_is_inclusive():
    holiday_evaluation = datetime(2025, 12, 26, 12, tzinfo=timezone.utc)
    scan = holiday_evaluation - timedelta(hours=48)
    assert evaluate([scan], evaluated_at=holiday_evaluation) == EligibilityResult(
        True, ReasonCode.ELIGIBLE
    )


def test_delivered_package_is_excluded():
    assert evaluate([scan_ago(72)], delivered=True) == EligibilityResult(
        False, ReasonCode.DELIVERED
    )


def test_already_late_package_is_excluded():
    assert evaluate([scan_ago(72)], already_late=True) == EligibilityResult(
        False, ReasonCode.ALREADY_LATE
    )


def test_delivered_precedes_already_late_when_both_flags_are_true():
    assert evaluate([scan_ago(72)], delivered=True, already_late=True) == EligibilityResult(
        False, ReasonCode.DELIVERED
    )


def test_delivered_precedes_missing_scan_history():
    assert evaluate([], delivered=True) == EligibilityResult(False, ReasonCode.DELIVERED)


def test_previously_alerted_same_episode_is_suppressed():
    scan = scan_ago(72)
    prior = PriorAlertState(PACKAGE_ID, scan)
    assert evaluate([scan], prior_alert=prior) == EligibilityResult(
        False, ReasonCode.ALREADY_ALERTED
    )


def test_equal_episode_timestamps_with_different_offsets_are_same_episode():
    scan_utc = scan_ago(72)
    offset = timezone(timedelta(hours=-5))
    scan_local = scan_utc.astimezone(offset)
    prior = PriorAlertState(PACKAGE_ID, scan_utc.astimezone(timezone.utc))
    assert evaluate([scan_local], prior_alert=prior) == EligibilityResult(
        False, ReasonCode.ALREADY_ALERTED
    )


def test_newer_scan_starts_new_stalled_episode():
    prior_scan = scan_ago(100)
    new_scan = scan_ago(48)
    prior = PriorAlertState(PACKAGE_ID, prior_scan)
    assert evaluate([new_scan], prior_alert=prior) == EligibilityResult(
        True, ReasonCode.ELIGIBLE
    )


def test_prior_alert_newer_than_latest_scan_is_inconsistent():
    latest = scan_ago(72)
    prior = PriorAlertState(PACKAGE_ID, scan_ago(48))
    assert evaluate([latest], prior_alert=prior) == EligibilityResult(
        False, ReasonCode.INCONSISTENT_ALERT_STATE
    )


def test_malformed_scan_timestamp_is_rejected():
    assert evaluate(["not-a-timestamp"]) == EligibilityResult(
        False, ReasonCode.INVALID_SCAN_TIMESTAMP
    )


def test_future_scan_timestamp_is_rejected():
    future = EVALUATED_AT + timedelta(seconds=1)
    assert evaluate([future]) == EligibilityResult(False, ReasonCode.INVALID_SCAN_TIMESTAMP)


def test_timezone_naive_scan_timestamp_is_rejected():
    naive = EVALUATED_AT.replace(tzinfo=None)
    assert evaluate([naive]) == EligibilityResult(False, ReasonCode.INVALID_SCAN_TIMESTAMP)


def test_equivalent_scan_offsets_produce_same_decision():
    scan_utc = scan_ago(49)
    scan_offset = scan_utc.astimezone(timezone(timedelta(hours=5, minutes=30)))
    assert evaluate([scan_utc]) == evaluate([scan_offset])


def test_timezone_naive_evaluation_time_is_rejected():
    naive = EVALUATED_AT.replace(tzinfo=None)
    assert evaluate([scan_ago(72)], evaluated_at=naive) == EligibilityResult(
        False, ReasonCode.INVALID_EVALUATION_TIME
    )


@pytest.mark.parametrize("threshold", [0, -1])
def test_non_positive_threshold_is_rejected(threshold):
    assert evaluate([scan_ago(72)], threshold_hours=threshold) == EligibilityResult(
        False, ReasonCode.INVALID_THRESHOLD
    )


@pytest.mark.parametrize("threshold", [float("nan"), float("inf"), float("-inf")])
def test_non_finite_threshold_is_rejected(threshold):
    assert evaluate([scan_ago(72)], threshold_hours=threshold) == EligibilityResult(
        False, ReasonCode.INVALID_THRESHOLD
    )


@pytest.mark.parametrize("threshold", [True, "48", None])
def test_non_numeric_or_boolean_threshold_is_rejected(threshold):
    assert evaluate([scan_ago(72)], threshold_hours=threshold) == EligibilityResult(
        False, ReasonCode.INVALID_THRESHOLD
    )


def test_whitespace_only_package_id_is_rejected():
    assert evaluate([scan_ago(72)], package_id="  \t ") == EligibilityResult(
        False, ReasonCode.INVALID_PACKAGE_STATE
    )


def test_non_boolean_package_state_flag_is_rejected():
    assert evaluate([scan_ago(72)], delivered=1) == EligibilityResult(
        False, ReasonCode.INVALID_PACKAGE_STATE
    )


def test_prior_alert_for_different_package_is_rejected():
    prior = PriorAlertState("another-synthetic-package", scan_ago(72))
    assert evaluate([scan_ago(80)], prior_alert=prior) == EligibilityResult(
        False, ReasonCode.INVALID_ALERT_STATE
    )


def test_timezone_naive_prior_alert_timestamp_is_rejected():
    prior = PriorAlertState(PACKAGE_ID, scan_ago(72).replace(tzinfo=None))
    assert evaluate([scan_ago(80)], prior_alert=prior) == EligibilityResult(
        False, ReasonCode.INVALID_ALERT_STATE
    )


def test_future_prior_alert_timestamp_is_rejected():
    prior = PriorAlertState(PACKAGE_ID, EVALUATED_AT + timedelta(seconds=1))
    assert evaluate([scan_ago(80)], prior_alert=prior) == EligibilityResult(
        False, ReasonCode.INVALID_ALERT_STATE
    )


def test_validation_order_evaluation_time_precedes_invalid_threshold_and_scan():
    result = evaluate(
        ["bad"],
        evaluated_at=EVALUATED_AT.replace(tzinfo=None),
        threshold_hours=float("nan"),
    )
    assert result == EligibilityResult(False, ReasonCode.INVALID_EVALUATION_TIME)


def test_identical_repeated_evaluation_is_deterministic():
    arguments = {"scan_times": [scan_ago(49)]}
    first = evaluate(**arguments)
    second = evaluate(**arguments)
    assert first == second == EligibilityResult(True, ReasonCode.ELIGIBLE)


def test_scan_input_list_is_not_mutated():
    scans = [scan_ago(10), scan_ago(60), scan_ago(55)]
    original = list(scans)
    evaluate(scans)
    assert scans == original

def test_valid_old_scan_with_future_scan_is_rejected():
    scans = [
        scan_ago(72),
        EVALUATED_AT + timedelta(seconds=1),
    ]

    result = evaluate(scans)

    assert result == EligibilityResult(
        False, ReasonCode.INVALID_SCAN_TIMESTAMP
    )