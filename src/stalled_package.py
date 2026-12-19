"""Pure eligibility logic for the synthetic stalled-package prototype."""

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from enum import Enum
import math
from typing import Optional, Sequence


class ReasonCode(str, Enum):
    """Stable decision and validation reason identifiers."""

    NO_VALID_SCAN = "NO_VALID_SCAN"
    INVALID_EVALUATION_TIME = "INVALID_EVALUATION_TIME"
    INVALID_THRESHOLD = "INVALID_THRESHOLD"
    INVALID_PACKAGE_STATE = "INVALID_PACKAGE_STATE"
    INVALID_ALERT_STATE = "INVALID_ALERT_STATE"
    INVALID_SCAN_TIMESTAMP = "INVALID_SCAN_TIMESTAMP"
    INCONSISTENT_ALERT_STATE = "INCONSISTENT_ALERT_STATE"
    DELIVERED = "DELIVERED"
    ALREADY_LATE = "ALREADY_LATE"
    ALREADY_ALERTED = "ALREADY_ALERTED"
    BELOW_THRESHOLD = "BELOW_THRESHOLD"
    ELIGIBLE = "ELIGIBLE"


@dataclass(frozen=True)
class PriorAlertState:
    """Caller-supplied alert state for one package episode."""

    package_id: str
    scan_timestamp: datetime


@dataclass(frozen=True)
class EligibilityResult:
    """Eligibility decision paired with its stable reason code."""

    eligible: bool
    reason: ReasonCode


def _to_utc(value: object) -> Optional[datetime]:
    """Return an aware datetime normalized to UTC, otherwise None."""
    if not isinstance(value, datetime) or value.tzinfo is None:
        return None
    try:
        if value.utcoffset() is None:
            return None
        return value.astimezone(timezone.utc)
    except (OverflowError, TypeError, ValueError):
        return None


def _result(reason: ReasonCode) -> EligibilityResult:
    return EligibilityResult(eligible=(reason is ReasonCode.ELIGIBLE), reason=reason)


def detect_stalled_package(
    *,
    package_id: str,
    scan_times: Sequence[datetime],
    evaluated_at: datetime,
    delivered: bool,
    already_late: bool,
    threshold_hours: float = 48.0,
    prior_alert: Optional[PriorAlertState] = None,
) -> EligibilityResult:
    """Decide eligibility from supplied scan history and package state.

    Validation precedence: evaluation time, threshold, package state,
    prior-alert state, then scan timestamps. Eligibility precedence follows
    the approved plan: delivered, already late, no scan, inconsistent prior
    alert, already alerted, below threshold, eligible.
    """
    evaluated_utc = _to_utc(evaluated_at)
    if evaluated_utc is None:
        return _result(ReasonCode.INVALID_EVALUATION_TIME)

    if isinstance(threshold_hours, bool) or not isinstance(threshold_hours, (int, float)):
        return _result(ReasonCode.INVALID_THRESHOLD)
    if isinstance(threshold_hours, float) and not math.isfinite(threshold_hours):
        return _result(ReasonCode.INVALID_THRESHOLD)
    if threshold_hours <= 0:
        return _result(ReasonCode.INVALID_THRESHOLD)

    if (
        not isinstance(package_id, str)
        or not package_id.strip()
        or type(delivered) is not bool
        or type(already_late) is not bool
    ):
        return _result(ReasonCode.INVALID_PACKAGE_STATE)

    prior_alert_utc: Optional[datetime] = None
    if prior_alert is not None:
        if (
            not isinstance(prior_alert, PriorAlertState)
            or prior_alert.package_id != package_id
        ):
            return _result(ReasonCode.INVALID_ALERT_STATE)
        prior_alert_utc = _to_utc(prior_alert.scan_timestamp)
        if prior_alert_utc is None or prior_alert_utc > evaluated_utc:
            return _result(ReasonCode.INVALID_ALERT_STATE)

    if not isinstance(scan_times, Sequence) or isinstance(scan_times, (str, bytes)):
        return _result(ReasonCode.INVALID_SCAN_TIMESTAMP)

    latest_scan_utc: Optional[datetime] = None
    for scan_time in scan_times:
        scan_utc = _to_utc(scan_time)
        if scan_utc is None or scan_utc > evaluated_utc:
            return _result(ReasonCode.INVALID_SCAN_TIMESTAMP)
        if latest_scan_utc is None or scan_utc > latest_scan_utc:
            latest_scan_utc = scan_utc

    # Eligibility reason precedence when multiple exclusions apply.
    if delivered:
        return _result(ReasonCode.DELIVERED)
    if already_late:
        return _result(ReasonCode.ALREADY_LATE)
    if latest_scan_utc is None:
        return _result(ReasonCode.NO_VALID_SCAN)
    if prior_alert_utc is not None and prior_alert_utc > latest_scan_utc:
        return _result(ReasonCode.INCONSISTENT_ALERT_STATE)
    if prior_alert_utc is not None and prior_alert_utc == latest_scan_utc:
        return _result(ReasonCode.ALREADY_ALERTED)

    elapsed_hours = (evaluated_utc - latest_scan_utc).total_seconds() / 3600.0
    if elapsed_hours < threshold_hours:
        return _result(ReasonCode.BELOW_THRESHOLD)
    return _result(ReasonCode.ELIGIBLE)
