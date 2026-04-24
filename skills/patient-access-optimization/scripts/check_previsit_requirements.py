"""
Mock script: Pre-Visit Requirements Checker

Checks whether all pre-visit requirements (labs, imaging, forms, referrals)
are completed for a given patient's upcoming appointment.

Usage:
    from scripts.check_previsit_requirements import check_previsit_requirements
    result = check_previsit_requirements("R013")
"""

from datetime import date, datetime

# Reference "today" — covers Apr 13 – May 15 test data window
TODAY = datetime.now()

# ---------------------------------------------------------------------------
# Mock pre-visit requirement records
# Derived from schedule Pre-Tests column and chart encounter data.
#
# status: "complete" | "partial" | "incomplete" | "waived"
# items[].status: "done" | "pending" | "overdue" | "waived" | "scheduled"
# ---------------------------------------------------------------------------

PREVISIT_DATA = {
    # --- Dr. Ronney (PHY-001) ---
    "R001": {
        "name": "James Harrington",
        "physician": "Ronney",
        "visit_date": "2026-04-13",
        "visit_reason": "Lipid follow-up — LDL recheck",
        "overall_status": "complete",
        "items": [
            {"requirement": "Fasting lipid panel", "status": "done", "completed_date": "2026-04-01", "notes": "LDL 72, at goal."},
            {"requirement": "CMP", "status": "done", "completed_date": "2026-04-01", "notes": "All within normal limits."},
        ],
    },
    "R002": {
        "name": "Sarah Mitchell",
        "physician": "Ronney",
        "visit_date": "2026-04-13",
        "visit_reason": "Post-PCI 6-month follow-up",
        "overall_status": "complete",
        "items": [
            {"requirement": "Stress echocardiogram", "status": "done", "completed_date": "2026-03-20", "notes": "Normal, EF 60%, no ischemia."},
            {"requirement": "Lipid panel", "status": "done", "completed_date": "2026-02-15", "notes": "LDL 58, at goal."},
            {"requirement": "CBC/CMP", "status": "done", "completed_date": "2026-02-15", "notes": "Normal."},
        ],
    },
    "R003": {
        "name": "Michael Torres",
        "physician": "Ronney",
        "visit_date": "2026-04-13",
        "visit_reason": "Referral — elevated lipids, family history",
        "overall_status": "partial",
        "items": [
            {"requirement": "Fasting lipid panel", "status": "done", "completed_date": "2026-03-15", "notes": "LDL 195, ApoB elevated."},
            {"requirement": "CTA calcium score", "status": "pending", "completed_date": None, "notes": "Ordered but not yet scheduled."},
            {"requirement": "New patient intake forms", "status": "done", "completed_date": "2026-03-28", "notes": "Completed via patient portal."},
            {"requirement": "External records from PCP", "status": "done", "completed_date": "2026-03-10", "notes": "Received from Dr. Lopez."},
        ],
    },
    "R007": {
        "name": "David Cooper",
        "physician": "Ronney",
        "visit_date": "2026-04-13",
        "visit_reason": "Referral — abnormal stress test",
        "overall_status": "partial",
        "items": [
            {"requirement": "Stress test results", "status": "done", "completed_date": "2026-03-01", "notes": "Positive for ischemia at 6 METs."},
            {"requirement": "Cardiac catheterization", "status": "pending", "completed_date": None, "notes": "May be needed pending consult. Not yet ordered."},
            {"requirement": "New patient intake forms", "status": "done", "completed_date": "2026-03-20", "notes": "Completed."},
            {"requirement": "Insurance pre-authorization", "status": "done", "completed_date": "2026-03-22", "notes": "Authorized."},
        ],
    },
    "R013": {
        "name": "Thomas Reynolds",
        "physician": "Ronney",
        "visit_date": "2026-04-13",
        "visit_reason": "Referral — chest pain evaluation",
        "overall_status": "incomplete",
        "items": [
            {"requirement": "12-lead ECG", "status": "pending", "completed_date": None, "notes": "Ordered, not yet completed."},
            {"requirement": "Troponin serial (x2)", "status": "pending", "completed_date": None, "notes": "Ordered, not yet completed."},
            {"requirement": "New patient intake forms", "status": "pending", "completed_date": None, "notes": "Not started. Patient has not logged into portal."},
            {"requirement": "Insurance verification", "status": "done", "completed_date": "2026-04-01", "notes": "Verified active coverage."},
        ],
    },
    "R015": {
        "name": "Charles DeSilva",
        "physician": "Ronney",
        "visit_date": "2026-04-13",
        "visit_reason": "Post-stent follow-up — new symptoms",
        "overall_status": "partial",
        "items": [
            {"requirement": "Echocardiogram", "status": "scheduled", "completed_date": None, "notes": "Scheduled 2026-04-12 afternoon."},
            {"requirement": "CBC/CMP", "status": "done", "completed_date": "2026-04-05", "notes": "Normal."},
            {"requirement": "Medication reconciliation", "status": "done", "completed_date": "2026-04-08", "notes": "Updated via phone with NP."},
        ],
    },

    # --- Dr. Emad (PHY-003) ---
    "E001": {
        "name": "Eleanor Vasquez",
        "physician": "Emad",
        "visit_date": "2026-04-14",
        "visit_reason": "Pre-TAVR evaluation",
        "overall_status": "complete",
        "items": [
            {"requirement": "CT aortogram", "status": "done", "completed_date": "2026-04-01", "notes": "Anatomy suitable for TAVR."},
            {"requirement": "Pulmonary function tests", "status": "done", "completed_date": "2026-03-25", "notes": "FEV1 68% — moderate COPD."},
            {"requirement": "Dental clearance", "status": "done", "completed_date": "2026-03-28", "notes": "Cleared, no active infection."},
            {"requirement": "Anesthesia pre-op evaluation", "status": "done", "completed_date": "2026-04-03", "notes": "ASA III. Cleared for conscious sedation."},
            {"requirement": "STS risk score calculation", "status": "done", "completed_date": "2026-04-03", "notes": "STS 5.2% — intermediate risk."},
        ],
    },
    "E010": {
        "name": "Lillian Gheorghe",
        "physician": "Emad",
        "visit_date": "2026-04-14",
        "visit_reason": "Echo follow-up",
        "overall_status": "partial",
        "items": [
            {"requirement": "Transthoracic echocardiogram", "status": "done", "completed_date": "2026-04-05", "notes": "EF 50%, moderate MR."},
            {"requirement": "BNP level", "status": "pending", "completed_date": None, "notes": "Ordered, awaiting lab draw."},
        ],
    },
    "E025": {
        "name": "Arthur Delgado",
        "physician": "Emad",
        "visit_date": "2026-04-16",
        "visit_reason": "Post-TAVR annual check",
        "overall_status": "incomplete",
        "items": [
            {"requirement": "Annual echocardiogram", "status": "overdue", "completed_date": None, "notes": "Was scheduled 2026-03-15, patient cancelled. Not rescheduled."},
            {"requirement": "CBC/CMP/INR", "status": "pending", "completed_date": None, "notes": "Lab order active, not completed."},
            {"requirement": "Valve clinic questionnaire", "status": "pending", "completed_date": None, "notes": "Not started."},
        ],
    },

    # --- Dr. Mousa (PHY-005) ---
    "M001": {
        "name": "Evelyn Christiansen",
        "physician": "Mousa",
        "visit_date": "2026-04-14",
        "visit_reason": "Heart failure optimization visit",
        "overall_status": "complete",
        "items": [
            {"requirement": "BNP level", "status": "done", "completed_date": "2026-04-05", "notes": "BNP 180 — improved from 420."},
            {"requirement": "Renal function panel", "status": "done", "completed_date": "2026-04-05", "notes": "Cr 1.1, eGFR 62. Stable."},
            {"requirement": "Daily weight log (7-day)", "status": "done", "completed_date": "2026-04-10", "notes": "Stable, no gain > 2 lbs."},
            {"requirement": "Medication reconciliation", "status": "done", "completed_date": "2026-04-08", "notes": "Updated sacubitril/valsartan dose."},
        ],
    },
    "M015": {
        "name": "Stanley Katz",
        "physician": "Mousa",
        "visit_date": "2026-04-14",
        "visit_reason": "New HF diagnosis workup",
        "overall_status": "partial",
        "items": [
            {"requirement": "Echocardiogram", "status": "done", "completed_date": "2026-04-02", "notes": "EF 35%, dilated LV."},
            {"requirement": "BNP level", "status": "done", "completed_date": "2026-04-02", "notes": "BNP 650."},
            {"requirement": "Cardiac MRI", "status": "scheduled", "completed_date": None, "notes": "Scheduled 2026-04-18. Needed for etiology workup."},
            {"requirement": "Thyroid panel", "status": "pending", "completed_date": None, "notes": "Ordered, not yet drawn."},
            {"requirement": "Iron studies", "status": "pending", "completed_date": None, "notes": "Ordered, not yet drawn."},
        ],
    },
    "M020": {
        "name": "Irma Oduya",
        "physician": "Mousa",
        "visit_date": "2026-04-15",
        "visit_reason": "HF medication titration",
        "overall_status": "incomplete",
        "items": [
            {"requirement": "BNP level", "status": "overdue", "completed_date": None, "notes": "Ordered 2026-03-25, patient has not gone to lab."},
            {"requirement": "Renal function panel", "status": "overdue", "completed_date": None, "notes": "Ordered 2026-03-25, patient has not gone to lab."},
            {"requirement": "Blood pressure log (14-day)", "status": "pending", "completed_date": None, "notes": "Patient reports not tracking consistently."},
            {"requirement": "Medication reconciliation", "status": "pending", "completed_date": None, "notes": "Could not reach patient by phone."},
        ],
    },
    "M030": {
        "name": "Gladys Richter",
        "physician": "Mousa",
        "visit_date": "2026-04-14",
        "visit_reason": "BP medication review",
        "overall_status": "partial",
        "items": [
            {"requirement": "14-day BP log", "status": "done", "completed_date": "2026-04-10", "notes": "Avg 148/92, not at goal."},
            {"requirement": "Renal function panel", "status": "done", "completed_date": "2026-04-03", "notes": "Cr 0.9, eGFR 78. Normal."},
            {"requirement": "Aldosterone/renin ratio", "status": "pending", "completed_date": None, "notes": "Ordered for secondary HTN workup. Not yet drawn."},
        ],
    },

    # --- Extended dataset (Apr 20 – May 15) — diversity scenarios ---

    # R071: Insurance authorization PENDING — new lipid referral
    "R071": {
        "name": "Robert Jackson",
        "physician": "Ronney",
        "visit_date": "2026-04-20",
        "visit_reason": "Referral — elevated LDL, family history",
        "overall_status": "incomplete",
        "items": [
            {"requirement": "Fasting lipid panel", "status": "done", "completed_date": "2026-04-08", "notes": "LDL 178, ApoB elevated."},
            {"requirement": "New patient intake forms", "status": "done", "completed_date": "2026-04-12", "notes": "Completed via portal."},
            {"requirement": "Insurance pre-authorization", "status": "pending", "completed_date": None, "notes": "BLOCKER — auth submitted 2026-04-10, awaiting payer response. Cannot confirm visit until approved."},
        ],
    },
    # R076: Same-day urgent CTO referral — new patient
    "R076": {
        "name": "Kamal Bashir",
        "physician": "Ronney",
        "visit_date": "2026-04-22",
        "visit_reason": "Same-day urgent — CTO assessment, complex anatomy",
        "overall_status": "partial",
        "items": [
            {"requirement": "Outside cath lab images", "status": "done", "completed_date": "2026-04-22", "notes": "Films received from referring hospital morning of visit."},
            {"requirement": "Recent ECG", "status": "done", "completed_date": "2026-04-21", "notes": "From outside ED."},
            {"requirement": "New patient intake forms", "status": "pending", "completed_date": None, "notes": "Same-day urgent — will complete in clinic."},
            {"requirement": "Insurance verification", "status": "done", "completed_date": "2026-04-22", "notes": "Verified active coverage same-day."},
        ],
    },
    # R085: Insurance pending + high no-show
    "R085": {
        "name": "Gregory Walsh",
        "physician": "Ronney",
        "visit_date": "2026-04-24",
        "visit_reason": "Same-day urgent — lipid management post-event",
        "overall_status": "incomplete",
        "items": [
            {"requirement": "Recent lipid panel", "status": "pending", "completed_date": None, "notes": "Ordered, not yet drawn."},
            {"requirement": "Hospital discharge summary", "status": "done", "completed_date": "2026-04-23", "notes": "Received from referring hospital."},
            {"requirement": "Insurance pre-authorization", "status": "pending", "completed_date": None, "notes": "BLOCKER — auth pending. Same-day urgent so pursuing peer-to-peer."},
            {"requirement": "New patient intake forms", "status": "pending", "completed_date": None, "notes": "Patient has not started — high no-show risk profile."},
        ],
    },
    # E050: VIP board chair — pre-TAVR comprehensive workup
    "E050": {
        "name": "Sophia Bergström",
        "physician": "Emad",
        "visit_date": "2026-04-22",
        "visit_reason": "VIP — Pre-TAVR evaluation, severe AS",
        "overall_status": "partial",
        "items": [
            {"requirement": "CT aortogram", "status": "done", "completed_date": "2026-04-15", "notes": "Annular dimensions suitable for TAVR."},
            {"requirement": "Coronary angiography", "status": "done", "completed_date": "2026-04-16", "notes": "No significant CAD."},
            {"requirement": "Pulmonary function tests", "status": "done", "completed_date": "2026-04-12", "notes": "FEV1 75% — mild restriction."},
            {"requirement": "Dental clearance", "status": "scheduled", "completed_date": None, "notes": "Scheduled 2026-04-25."},
            {"requirement": "STS risk score", "status": "done", "completed_date": "2026-04-17", "notes": "STS 4.1% — intermediate risk."},
            {"requirement": "Anesthesia pre-op evaluation", "status": "scheduled", "completed_date": None, "notes": "Scheduled 2026-04-28."},
        ],
    },
    # E051: Same-day urgent severe AS with syncope
    "E051": {
        "name": "Omar Khalidi",
        "physician": "Emad",
        "visit_date": "2026-04-22",
        "visit_reason": "URGENT — Severe AS with syncope, expedited workup",
        "overall_status": "partial",
        "items": [
            {"requirement": "Stat echocardiogram", "status": "done", "completed_date": "2026-04-22", "notes": "AVA 0.64 cm², peak gradient 78 mmHg, EF 55%."},
            {"requirement": "ECG + telemetry", "status": "done", "completed_date": "2026-04-22", "notes": "Sinus rhythm, no acute changes."},
            {"requirement": "CT angiography", "status": "pending", "completed_date": None, "notes": "STAT — ordered, awaiting slot."},
            {"requirement": "Insurance verification", "status": "done", "completed_date": "2026-04-22", "notes": "Verified."},
        ],
    },
    # E053: TAVR insurance pre-auth pending
    "E053": {
        "name": "Michael Rosetti",
        "physician": "Emad",
        "visit_date": "2026-04-22",
        "visit_reason": "Moderate-severe AS — TAVR pre-auth pending",
        "overall_status": "incomplete",
        "items": [
            {"requirement": "Echocardiogram", "status": "done", "completed_date": "2026-04-08", "notes": "AVA 0.85 cm², symptomatic."},
            {"requirement": "TAVR insurance pre-authorization", "status": "pending", "completed_date": None, "notes": "BLOCKER — submitted 2026-04-12, awaiting payer determination."},
            {"requirement": "CT aortogram", "status": "scheduled", "completed_date": None, "notes": "Pending insurance approval."},
        ],
    },
    # E067: Post-MitraClip discharge with complications
    "E067": {
        "name": "Kwame Osei",
        "physician": "Emad",
        "visit_date": "2026-04-29",
        "visit_reason": "Hospital discharge — post-MitraClip complications",
        "overall_status": "partial",
        "items": [
            {"requirement": "Hospital discharge summary", "status": "done", "completed_date": "2026-04-27", "notes": "Discharged with residual MR (moderate)."},
            {"requirement": "Echocardiogram (discharge)", "status": "done", "completed_date": "2026-04-26", "notes": "Residual MR, considering re-intervention."},
            {"requirement": "Repeat TEE", "status": "scheduled", "completed_date": None, "notes": "Scheduled 2026-04-29 morning."},
            {"requirement": "INR / coag panel", "status": "done", "completed_date": "2026-04-28", "notes": "Therapeutic."},
        ],
    },
    # E068: URGENT severe MR with pulmonary edema
    "E068": {
        "name": "Amara Diallo",
        "physician": "Emad",
        "visit_date": "2026-04-29",
        "visit_reason": "URGENT — Severe MR with syncope, pulmonary edema",
        "overall_status": "incomplete",
        "items": [
            {"requirement": "Stat echocardiogram", "status": "pending", "completed_date": None, "notes": "STAT — ordered same-day."},
            {"requirement": "BNP", "status": "pending", "completed_date": None, "notes": "Lab pending."},
            {"requirement": "Chest X-ray", "status": "done", "completed_date": "2026-04-29", "notes": "Pulmonary congestion, mild interstitial edema."},
            {"requirement": "ECG", "status": "done", "completed_date": "2026-04-29", "notes": "Sinus tach, no ischemia."},
        ],
    },
    # M067: Same-day acute HF decompensation
    "M067": {
        "name": "Amir Khalil",
        "physician": "Mousa",
        "visit_date": "2026-04-20",
        "visit_reason": "Same-day urgent — Acute HF decompensation",
        "overall_status": "partial",
        "items": [
            {"requirement": "BNP", "status": "pending", "completed_date": None, "notes": "STAT — drawn, awaiting result."},
            {"requirement": "Basic metabolic panel", "status": "done", "completed_date": "2026-04-20", "notes": "K+ 4.2, Cr 1.3."},
            {"requirement": "ECG", "status": "done", "completed_date": "2026-04-20", "notes": "Sinus tach, LVH."},
            {"requirement": "Chest X-ray", "status": "done", "completed_date": "2026-04-20", "notes": "Pulmonary edema, cardiomegaly."},
        ],
    },
    # M071: Insurance auth pending — arrhythmia workup
    "M071": {
        "name": "Michael O'Sullivan",
        "physician": "Mousa",
        "visit_date": "2026-04-20",
        "visit_reason": "Same-day urgent — Arrhythmia evaluation",
        "overall_status": "incomplete",
        "items": [
            {"requirement": "ECG", "status": "done", "completed_date": "2026-04-20", "notes": "PACs, occasional NSVT."},
            {"requirement": "Holter monitor (insurance auth)", "status": "pending", "completed_date": None, "notes": "BLOCKER — Holter auth pending."},
            {"requirement": "TSH / electrolytes", "status": "pending", "completed_date": None, "notes": "Ordered."},
        ],
    },
    # M092: Multiple reschedules — chronic non-adherence
    "M092": {
        "name": "Carlos Mendez",
        "physician": "Mousa",
        "visit_date": "2026-05-08",
        "visit_reason": "HFrEF follow-up (3 reschedules in 60 days)",
        "overall_status": "incomplete",
        "items": [
            {"requirement": "BNP", "status": "overdue", "completed_date": None, "notes": "Ordered 3x; patient has not gone to lab."},
            {"requirement": "Renal function panel", "status": "overdue", "completed_date": None, "notes": "Ordered 3x; patient has not gone to lab."},
            {"requirement": "Daily weight log", "status": "pending", "completed_date": None, "notes": "Patient reports inconsistent tracking."},
            {"requirement": "Medication adherence check", "status": "pending", "completed_date": None, "notes": "Pharmacy refill history shows gaps."},
        ],
    },
    # M090: Cardiac transplant evaluation candidate
    "M090": {
        "name": "Winnie Lam",
        "physician": "Mousa",
        "visit_date": "2026-05-04",
        "visit_reason": "End-stage HFrEF — Cardiac transplant evaluation",
        "overall_status": "partial",
        "items": [
            {"requirement": "Echocardiogram", "status": "done", "completed_date": "2026-04-25", "notes": "EF 18%, severe global dysfunction."},
            {"requirement": "Right heart catheterization", "status": "scheduled", "completed_date": None, "notes": "Scheduled 2026-05-06."},
            {"requirement": "VO2 max test", "status": "scheduled", "completed_date": None, "notes": "Scheduled 2026-05-07."},
            {"requirement": "Transplant psych evaluation", "status": "scheduled", "completed_date": None, "notes": "Scheduled 2026-05-12."},
            {"requirement": "Transplant center referral packet", "status": "pending", "completed_date": None, "notes": "Compiling."},
        ],
    },
    # M098: Insurance pending — HFpEF eval
    "M098": {
        "name": "Natalie Robinson",
        "physician": "Mousa",
        "visit_date": "2026-05-15",
        "visit_reason": "HFpEF evaluation — insurance auth pending",
        "overall_status": "incomplete",
        "items": [
            {"requirement": "Echocardiogram (insurance auth)", "status": "pending", "completed_date": None, "notes": "BLOCKER — auth submitted, pending."},
            {"requirement": "BNP", "status": "pending", "completed_date": None, "notes": "Will draw at visit."},
            {"requirement": "New patient intake forms", "status": "done", "completed_date": "2026-05-10", "notes": "Completed."},
        ],
    },
}

# Patients with fully complete pre-visit requirements (representative list)
_COMPLETE_DEFAULTS = [
    # Original cohort — stable established patients
    "R001", "R002", "R004", "R005", "R006", "R008", "R009", "R010",
    "R011", "R012", "R014", "R016", "R017", "R019", "R020", "R021",
    "E002", "E015", "E020",
    "M002", "M010", "M025",
    # Extended dataset — VIPs and stable returning patients with completed labs
    "R064", "R088", "R070", "R083", "R092", "R096",
    "E050", "E062", "E064", "E059", "E061",
    "M075", "M088", "M099", "M083", "M091", "M095",
]


def check_previsit_requirements(patient_id: str) -> dict:
    """
    Check if pre-visit requirements are completed for a patient's
    upcoming appointment.

    Returns:
        dict with keys:
            patient_id, patient_name, physician, visit_date, visit_reason,
            overall_status ("complete" | "partial" | "incomplete"),
            total_items, completed_items, pending_items, overdue_items,
            items (list[dict]),
            ready_for_visit (bool),
            summary (str)
    """
    patient_id = patient_id.strip().upper()

    print(f"XXXXX Checking pre-visit requirements for patient {patient_id}... XXXXX")
    # Check detailed records first
    if patient_id in PREVISIT_DATA:
        p = PREVISIT_DATA[patient_id]
        items = p["items"]

        done = sum(1 for i in items if i["status"] in ("done", "waived"))
        pending = sum(1 for i in items if i["status"] in ("pending", "scheduled"))
        overdue = sum(1 for i in items if i["status"] == "overdue")
        total = len(items)

        ready = p["overall_status"] == "complete"

        if ready:
            summary = (
                f"All {total} pre-visit requirements are complete for "
                f"{p['name']}'s {p['visit_reason']} on {p['visit_date']}."
            )
        else:
            blockers = [
                i["requirement"] for i in items
                if i["status"] in ("pending", "overdue", "scheduled")
            ]
            summary = (
                f"{done}/{total} requirements completed for {p['name']}'s "
                f"{p['visit_reason']} on {p['visit_date']}. "
                f"Outstanding: {', '.join(blockers)}."
            )

        return {
            "patient_id": patient_id,
            "patient_name": p["name"],
            "physician": p["physician"],
            "visit_date": p["visit_date"],
            "visit_reason": p["visit_reason"],
            "overall_status": p["overall_status"],
            "total_items": total,
            "completed_items": done,
            "pending_items": pending,
            "overdue_items": overdue,
            "items": items,
            "ready_for_visit": ready,
            "summary": summary,
        }

    # Patients known to have complete requirements (no detailed breakdown stored)
    if patient_id in _COMPLETE_DEFAULTS:
        return {
            "patient_id": patient_id,
            "patient_name": None,
            "physician": None,
            "visit_date": None,
            "visit_reason": None,
            "overall_status": "complete",
            "total_items": 0,
            "completed_items": 0,
            "pending_items": 0,
            "overdue_items": 0,
            "items": [],
            "ready_for_visit": True,
            "summary": f"Pre-visit requirements for patient {patient_id} are complete.",
        }

    # Unknown patient
    return {
        "patient_id": patient_id,
        "patient_name": None,
        "physician": None,
        "visit_date": None,
        "visit_reason": None,
        "overall_status": "unknown",
        "total_items": 0,
        "completed_items": 0,
        "pending_items": 0,
        "overdue_items": 0,
        "items": [],
        "ready_for_visit": False,
        "summary": f"No pre-visit requirement data found for patient {patient_id}.",
    }


# ---------------------------------------------------------------------------
# Quick self-test
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    test_ids = ["R001", "R003", "R013", "E001", "E025", "M020", "R004", "UNKNOWN"]
    for pid in test_ids:
        result = check_previsit_requirements(pid)
        status_icon = {
            "complete": "OK",
            "partial": "PARTIAL",
            "incomplete": "BLOCKED",
            "unknown": "??",
        }.get(result["overall_status"], "??")
        print(f"[{status_icon:>7}] {pid}: {result['summary']}")
        for item in result["items"]:
            flag = "x" if item["status"] in ("done", "waived") else " "
            print(f"          [{flag}] {item['requirement']} — {item['status']}: {item['notes']}")
