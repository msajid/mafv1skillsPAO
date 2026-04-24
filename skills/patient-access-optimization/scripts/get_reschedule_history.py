"""
Mock script: Reschedule History Checker

Returns whether a patient has rescheduled any appointment (same or different
visit type) within the last 2 months, along with reschedule details.

Usage:
    from scripts.get_reschedule_history import get_reschedule_history
    result = get_reschedule_history("R016")
"""

from datetime import date, datetime

# Reference "today" for the mock data universe (covers Apr 13 – May 15 test data)
TODAY = datetime.now()

# Two-month lookback window
LOOKBACK_START = date(2026, 3, 15)

# ---------------------------------------------------------------------------
# Mock reschedule records
# Each entry: {original_date, original_reason, rescheduled_to, new_reason,
#              physician, initiated_by, reschedule_type}
# reschedule_type: "same" = same visit reason, "different" = changed reason
# ---------------------------------------------------------------------------

RESCHEDULE_RECORDS = {
    "R013": [
        {
            "original_date": "2026-03-20",
            "original_reason": "Chest pain evaluation",
            "rescheduled_to": "2026-04-13",
            "new_reason": "Chest pain evaluation",
            "physician": "Ronney",
            "initiated_by": "Patient",
            "reschedule_type": "same",
        },
    ],
    "R016": [
        {
            "original_date": "2026-02-18",
            "original_reason": "Lipid management adjustment",
            "rescheduled_to": "2026-03-15",
            "new_reason": "Lipid management adjustment",
            "physician": "Ronney",
            "initiated_by": "Patient",
            "reschedule_type": "same",
        },
        {
            "original_date": "2026-03-15",
            "original_reason": "Lipid management adjustment",
            "rescheduled_to": "2026-04-13",
            "new_reason": "Lipid management adjustment",
            "physician": "Ronney",
            "initiated_by": "Patient",
            "reschedule_type": "same",
        },
    ],
    "R018": [
        {
            "original_date": "2026-03-10",
            "original_reason": "Post-PCI medication review",
            "rescheduled_to": "2026-04-13",
            "new_reason": "Post-PCI medication review",
            "physician": "Ronney",
            "initiated_by": "Clinic",
            "reschedule_type": "same",
        },
    ],
    "E010": [
        {
            "original_date": "2026-03-12",
            "original_reason": "Echo follow-up",
            "rescheduled_to": "2026-04-14",
            "new_reason": "Echo follow-up",
            "physician": "Emad",
            "initiated_by": "Patient",
            "reschedule_type": "same",
        },
    ],
    "E025": [
        {
            "original_date": "2026-02-28",
            "original_reason": "Post-TAVR annual check",
            "rescheduled_to": "2026-04-16",
            "new_reason": "Post-TAVR annual check",
            "physician": "Emad",
            "initiated_by": "Patient",
            "reschedule_type": "same",
        },
    ],
    "M020": [
        {
            "original_date": "2026-03-01",
            "original_reason": "HF follow-up",
            "rescheduled_to": "2026-03-22",
            "new_reason": "HF follow-up",
            "physician": "Mousa",
            "initiated_by": "Patient",
            "reschedule_type": "same",
        },
        {
            "original_date": "2026-03-22",
            "original_reason": "HF follow-up",
            "rescheduled_to": "2026-04-15",
            "new_reason": "HF medication titration",
            "physician": "Mousa",
            "initiated_by": "Clinic",
            "reschedule_type": "different",
        },
    ],
    "M030": [
        {
            "original_date": "2026-03-10",
            "original_reason": "BP medication review",
            "rescheduled_to": "2026-04-14",
            "new_reason": "BP medication review",
            "physician": "Mousa",
            "initiated_by": "Patient",
            "reschedule_type": "same",
        },
    ],

    # --- Extended dataset (Apr 20 – May 15) ---
    # M092: Carlos Mendez — 3 reschedules in 60 days (chronic non-adherence pattern)
    "M092": [
        {
            "original_date": "2026-03-18",
            "original_reason": "HFrEF medication review",
            "rescheduled_to": "2026-04-05",
            "new_reason": "HFrEF medication review",
            "physician": "Mousa",
            "initiated_by": "Patient",
            "reschedule_type": "same",
        },
        {
            "original_date": "2026-04-05",
            "original_reason": "HFrEF medication review",
            "rescheduled_to": "2026-04-22",
            "new_reason": "HFrEF medication review",
            "physician": "Mousa",
            "initiated_by": "Patient",
            "reschedule_type": "same",
        },
        {
            "original_date": "2026-04-22",
            "original_reason": "HFrEF medication review",
            "rescheduled_to": "2026-05-08",
            "new_reason": "HFrEF follow-up",
            "physician": "Mousa",
            "initiated_by": "Patient",
            "reschedule_type": "same",
        },
    ],
    # E024: Donna Hall — moved from previous week (clinic-initiated, common scenario)
    "E024": [
        {
            "original_date": "2026-04-15",
            "original_reason": "Post-TAVR medication review",
            "rescheduled_to": "2026-05-13",
            "new_reason": "Post-TAVR medication review",
            "physician": "Emad",
            "initiated_by": "Clinic",
            "reschedule_type": "same",
        },
    ],
    # R067: Marcus Williams — repeat rescheduler with high no-show pattern
    "R067": [
        {
            "original_date": "2026-03-20",
            "original_reason": "Lipid medication check",
            "rescheduled_to": "2026-04-20",
            "new_reason": "Lipid medication check",
            "physician": "Ronney",
            "initiated_by": "Patient",
            "reschedule_type": "same",
        },
    ],
    # R093: Vincent Torres — old booking (16+ months ago) keeps getting pushed
    "R093": [
        {
            "original_date": "2026-03-25",
            "original_reason": "CAD medication adherence",
            "rescheduled_to": "2026-04-27",
            "new_reason": "CAD medication adherence",
            "physician": "Ronney",
            "initiated_by": "Clinic",
            "reschedule_type": "same",
        },
    ],
    # E055: James Murphy — 3 prior no-shows + recent reschedule
    "E055": [
        {
            "original_date": "2026-04-08",
            "original_reason": "Aortic stenosis consult",
            "rescheduled_to": "2026-05-04",
            "new_reason": "Aortic stenosis consult",
            "physician": "Emad",
            "initiated_by": "Patient",
            "reschedule_type": "same",
        },
    ],
    # M079: Thomas Bradley — syncope workup, repeated reschedules
    "M079": [
        {
            "original_date": "2026-03-30",
            "original_reason": "Syncope follow-up — loop recorder",
            "rescheduled_to": "2026-04-28",
            "new_reason": "Syncope follow-up — loop recorder",
            "physician": "Mousa",
            "initiated_by": "Patient",
            "reschedule_type": "same",
        },
        {
            "original_date": "2026-04-28",
            "original_reason": "Syncope follow-up — loop recorder",
            "rescheduled_to": "2026-05-12",
            "new_reason": "Syncope follow-up — loop recorder",
            "physician": "Mousa",
            "initiated_by": "Patient",
            "reschedule_type": "same",
        },
    ],
}


def get_reschedule_history(patient_id: str) -> dict:
    """
    Check if a patient previously rescheduled any appointment within
    the last 2 months (since 2026-02-16).

    Returns:
        dict with keys:
            patient_id, has_rescheduled (bool),
            reschedule_count, same_reason_count, different_reason_count,
            records (list[dict]),
            summary (str)
    """
    patient_id = patient_id.strip().upper()
    
    print(f"XXXXX Checking reschedule history for patient {patient_id}... XXXXX")   

    records = RESCHEDULE_RECORDS.get(patient_id, [])

    # Filter to 2-month window
    in_window = []
    for r in records:
        orig = date.fromisoformat(r["original_date"])
        if LOOKBACK_START <= orig <= TODAY:
            in_window.append(r)

    same = sum(1 for r in in_window if r["reschedule_type"] == "same")
    diff = sum(1 for r in in_window if r["reschedule_type"] == "different")

    has_rescheduled = len(in_window) > 0

    if not has_rescheduled:
        summary = f"Patient {patient_id} has no reschedules in the last 2 months."
    else:
        parts = []
        if same:
            parts.append(f"{same} same-reason")
        if diff:
            parts.append(f"{diff} different-reason")
        summary = (
            f"Patient {patient_id} rescheduled {len(in_window)} time(s) "
            f"in the last 2 months ({', '.join(parts)})."
        )

    return {
        "patient_id": patient_id,
        "has_rescheduled": has_rescheduled,
        "reschedule_count": len(in_window),
        "same_reason_count": same,
        "different_reason_count": diff,
        "records": in_window,
        "summary": summary,
    }


# ---------------------------------------------------------------------------
# Quick self-test
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    for pid in ["R001", "R016", "M020", "E025", "UNKNOWN"]:
        result = get_reschedule_history(pid)
        print(f"{pid}: {result['summary']}")
        for rec in result["records"]:
            print(f"    {rec['original_date']} -> {rec['rescheduled_to']} "
                  f"({rec['reschedule_type']}, by {rec['initiated_by']})")
