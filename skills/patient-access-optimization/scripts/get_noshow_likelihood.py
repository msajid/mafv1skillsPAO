"""
Mock script: No-Show Likelihood Calculator

Returns a no-show likelihood percentage for a given patient ID based on
historical chart data (no-show counts, confirmation status, booking age,
and appointment-type factors).

Usage:
    from scripts.get_noshow_likelihood import get_noshow_likelihood
    result = get_noshow_likelihood("R016")
"""

# ---------------------------------------------------------------------------
# Mock patient data extracted from chart and schedule files
# Format: patient_id -> {
#     "name", "physician", "no_shows", "total_visits",
#     "confirmed", "complexity", "new_patient", "no_show_risk_flag"
# }
# ---------------------------------------------------------------------------

PATIENT_DATA = {
    # --- Dr. Ronney (PHY-001) ---
    "R001": {"name": "James Harrington", "physician": "Ronney", "no_shows": 0, "total_visits": 10, "confirmed": True, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "Low"},
    "R002": {"name": "Sarah Mitchell", "physician": "Ronney", "no_shows": 0, "total_visits": 8, "confirmed": True, "complexity": "Medium", "new_patient": False, "no_show_risk_flag": "Low"},
    "R003": {"name": "Michael Torres", "physician": "Ronney", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Unknown", "new_patient": True, "no_show_risk_flag": "Low"},
    "R004": {"name": "Linda Park", "physician": "Ronney", "no_shows": 0, "total_visits": 12, "confirmed": True, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "Low"},
    "R005": {"name": "Robert Al-Rashid", "physician": "Ronney", "no_shows": 0, "total_visits": 6, "confirmed": True, "complexity": "Medium", "new_patient": False, "no_show_risk_flag": "Low"},
    "R006": {"name": "Patricia Williams", "physician": "Ronney", "no_shows": 0, "total_visits": 10, "confirmed": True, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "Low"},
    "R007": {"name": "David Cooper", "physician": "Ronney", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Unknown", "new_patient": True, "no_show_risk_flag": "Medium"},
    "R008": {"name": "Maria Gonzalez", "physician": "Ronney", "no_shows": 0, "total_visits": 7, "confirmed": True, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "Low"},
    "R009": {"name": "William Baker", "physician": "Ronney", "no_shows": 0, "total_visits": 5, "confirmed": True, "complexity": "Medium", "new_patient": False, "no_show_risk_flag": "Low"},
    "R010": {"name": "Jennifer Patel", "physician": "Ronney", "no_shows": 0, "total_visits": 8, "confirmed": True, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "Low"},
    "R011": {"name": "Richard Nguyen", "physician": "Ronney", "no_shows": 0, "total_visits": 6, "confirmed": True, "complexity": "Medium", "new_patient": False, "no_show_risk_flag": "Low"},
    "R012": {"name": "Elizabeth Carter", "physician": "Ronney", "no_shows": 0, "total_visits": 9, "confirmed": True, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "Low"},
    "R013": {"name": "Thomas Reynolds", "physician": "Ronney", "no_shows": 0, "total_visits": 0, "confirmed": False, "complexity": "Unknown", "new_patient": True, "no_show_risk_flag": "Medium"},
    "R014": {"name": "Karen Yamamoto", "physician": "Ronney", "no_shows": 0, "total_visits": 10, "confirmed": True, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "Low"},
    "R015": {"name": "Charles DeSilva", "physician": "Ronney", "no_shows": 0, "total_visits": 7, "confirmed": True, "complexity": "Medium", "new_patient": False, "no_show_risk_flag": "Low"},
    "R016": {"name": "Susan Collins", "physician": "Ronney", "no_shows": 3, "total_visits": 10, "confirmed": False, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "Medium"},
    "R017": {"name": "Daniel Ibrahim", "physician": "Ronney", "no_shows": 0, "total_visits": 8, "confirmed": True, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "Low"},
    "R018": {"name": "Ahmed Hassan", "physician": "Ronney", "no_shows": 1, "total_visits": 6, "confirmed": True, "complexity": "Medium", "new_patient": False, "no_show_risk_flag": "Medium"},
    "R019": {"name": "Lisa Stewart", "physician": "Ronney", "no_shows": 0, "total_visits": 5, "confirmed": True, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "Low"},
    "R020": {"name": "Gregory Chen", "physician": "Ronney", "no_shows": 0, "total_visits": 9, "confirmed": True, "complexity": "Medium", "new_patient": False, "no_show_risk_flag": "Low"},
    "R021": {"name": "Fatima Al-Rashid", "physician": "Ronney", "no_shows": 0, "total_visits": 7, "confirmed": True, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "Low"},

    # --- Dr. Emad (PHY-003) ---
    "E001": {"name": "Eleanor Vasquez", "physician": "Emad", "no_shows": 0, "total_visits": 5, "confirmed": True, "complexity": "High", "new_patient": False, "no_show_risk_flag": "Low"},
    "E002": {"name": "Raymond O'Brien", "physician": "Emad", "no_shows": 0, "total_visits": 3, "confirmed": True, "complexity": "High", "new_patient": False, "no_show_risk_flag": "Low"},
    "E010": {"name": "Lillian Gheorghe", "physician": "Emad", "no_shows": 2, "total_visits": 6, "confirmed": False, "complexity": "Medium", "new_patient": False, "no_show_risk_flag": "Medium"},
    "E015": {"name": "Ernest Washington", "physician": "Emad", "no_shows": 0, "total_visits": 4, "confirmed": True, "complexity": "High", "new_patient": False, "no_show_risk_flag": "Low"},
    "E020": {"name": "Virginia Kowalski", "physician": "Emad", "no_shows": 1, "total_visits": 7, "confirmed": True, "complexity": "Medium", "new_patient": False, "no_show_risk_flag": "Low"},
    "E025": {"name": "Arthur Delgado", "physician": "Emad", "no_shows": 3, "total_visits": 8, "confirmed": False, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "High"},

    # --- Dr. Mousa (PHY-005) ---
    "M001": {"name": "Evelyn Christiansen", "physician": "Mousa", "no_shows": 0, "total_visits": 8, "confirmed": True, "complexity": "Medium", "new_patient": False, "no_show_risk_flag": "Low"},
    "M002": {"name": "Norman Ito", "physician": "Mousa", "no_shows": 0, "total_visits": 6, "confirmed": True, "complexity": "Medium", "new_patient": False, "no_show_risk_flag": "Low"},
    "M010": {"name": "Thelma Barros", "physician": "Mousa", "no_shows": 2, "total_visits": 10, "confirmed": True, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "Low"},
    "M015": {"name": "Stanley Katz", "physician": "Mousa", "no_shows": 0, "total_visits": 4, "confirmed": True, "complexity": "High", "new_patient": False, "no_show_risk_flag": "Low"},
    "M020": {"name": "Irma Oduya", "physician": "Mousa", "no_shows": 4, "total_visits": 11, "confirmed": False, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "High"},
    "M025": {"name": "Douglas Ferreira", "physician": "Mousa", "no_shows": 1, "total_visits": 7, "confirmed": True, "complexity": "Medium", "new_patient": False, "no_show_risk_flag": "Low"},
    "M030": {"name": "Gladys Richter", "physician": "Mousa", "no_shows": 3, "total_visits": 9, "confirmed": False, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "Medium"},

    # --- Extended dataset (Apr 20 – May 15) — diversity scenarios ---
    # High no-show risk patients (recurring move candidates)
    "R055": {"name": "Marcus Young", "physician": "Ronney", "no_shows": 3, "total_visits": 9, "confirmed": False, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "High"},
    "R060": {"name": "Harold Cooper", "physician": "Ronney", "no_shows": 2, "total_visits": 7, "confirmed": False, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "Medium"},
    "R067": {"name": "Marcus Williams", "physician": "Ronney", "no_shows": 4, "total_visits": 16, "confirmed": False, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "High"},
    "R080": {"name": "Luis Cardoso", "physician": "Ronney", "no_shows": 5, "total_visits": 14, "confirmed": False, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "High"},
    "R093": {"name": "Vincent Torres", "physician": "Ronney", "no_shows": 6, "total_visits": 18, "confirmed": False, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "High"},
    # VIP and same-day urgent new patients
    "R064": {"name": "David Chen", "physician": "Ronney", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Unknown", "new_patient": True, "no_show_risk_flag": "Low"},
    "R076": {"name": "Kamal Bashir", "physician": "Ronney", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Unknown", "new_patient": True, "no_show_risk_flag": "Low"},
    "R088": {"name": "Nicholas Carmichael", "physician": "Ronney", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Unknown", "new_patient": True, "no_show_risk_flag": "Low"},
    # Insurance-pending and translator-required
    "R071": {"name": "Robert Jackson", "physician": "Ronney", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Unknown", "new_patient": True, "no_show_risk_flag": "Medium"},
    "R072": {"name": "Maria Gonzalez", "physician": "Ronney", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Unknown", "new_patient": True, "no_show_risk_flag": "Low"},
    "R082": {"name": "Layla Al-Rashid", "physician": "Ronney", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Unknown", "new_patient": True, "no_show_risk_flag": "Low"},
    "R085": {"name": "Gregory Walsh", "physician": "Ronney", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Unknown", "new_patient": True, "no_show_risk_flag": "High"},
    # Frail elderly
    "R078": {"name": "Dorothy MacLeod", "physician": "Ronney", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Medium", "new_patient": True, "no_show_risk_flag": "Medium"},
    "R091": {"name": "Margaret Campbell", "physician": "Ronney", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Medium", "new_patient": True, "no_show_risk_flag": "Low"},

    # --- Dr. Emad extended ---
    # VIP patients
    "E050": {"name": "Sophia Bergström", "physician": "Emad", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "High", "new_patient": True, "no_show_risk_flag": "Low"},
    "E062": {"name": "Victoria Chen", "physician": "Emad", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "High", "new_patient": True, "no_show_risk_flag": "Low"},
    "E064": {"name": "Natalie Johnson", "physician": "Emad", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Medium", "new_patient": True, "no_show_risk_flag": "Low"},
    # Same-day urgent referrals
    "E051": {"name": "Omar Khalidi", "physician": "Emad", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "High", "new_patient": True, "no_show_risk_flag": "Medium"},
    "E057": {"name": "Hassan Al-Rashid", "physician": "Emad", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "High", "new_patient": True, "no_show_risk_flag": "Medium"},
    "E067": {"name": "Kwame Osei", "physician": "Emad", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "High", "new_patient": True, "no_show_risk_flag": "High"},
    "E068": {"name": "Amara Diallo", "physician": "Emad", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "High", "new_patient": True, "no_show_risk_flag": "Medium"},
    # Translator + insurance pending
    "E052": {"name": "Lin Chen", "physician": "Emad", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "High", "new_patient": True, "no_show_risk_flag": "Low"},
    "E053": {"name": "Michael Rosetti", "physician": "Emad", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Medium", "new_patient": True, "no_show_risk_flag": "Medium"},
    "E054": {"name": "Yuki Tanaka-West", "physician": "Emad", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Medium", "new_patient": True, "no_show_risk_flag": "Low"},
    "E061": {"name": "Klaus Bergmann", "physician": "Emad", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Medium", "new_patient": True, "no_show_risk_flag": "Low"},
    "E065": {"name": "Marco Benedetti", "physician": "Emad", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "High", "new_patient": True, "no_show_risk_flag": "Medium"},
    # High no-show risk
    "E055": {"name": "James Murphy", "physician": "Emad", "no_shows": 3, "total_visits": 7, "confirmed": False, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "High"},
    "E063": {"name": "Miguel Rodriguez", "physician": "Emad", "no_shows": 4, "total_visits": 8, "confirmed": False, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "High"},
    "E069": {"name": "Chen Wei", "physician": "Emad", "no_shows": 5, "total_visits": 9, "confirmed": False, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "High"},
    # Frail elderly
    "E059": {"name": "Eleanor Watson", "physician": "Emad", "no_shows": 0, "total_visits": 4, "confirmed": True, "complexity": "Medium", "new_patient": False, "no_show_risk_flag": "Low"},
    "E071": {"name": "Ahmed Hassan", "physician": "Emad", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Medium", "new_patient": True, "no_show_risk_flag": "Low"},

    # --- Dr. Mousa extended ---
    # Same-day urgent acute HF / arrhythmia
    "M067": {"name": "Amir Khalil", "physician": "Mousa", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "High", "new_patient": True, "no_show_risk_flag": "Low"},
    "M071": {"name": "Michael O'Sullivan", "physician": "Mousa", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Medium", "new_patient": True, "no_show_risk_flag": "Medium"},
    "M072": {"name": "Rosa Guerrero", "physician": "Mousa", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Medium", "new_patient": True, "no_show_risk_flag": "Low"},
    # VIP patients
    "M075": {"name": "Dr. Robert Chen", "physician": "Mousa", "no_shows": 0, "total_visits": 12, "confirmed": True, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "Low"},
    "M088": {"name": "Steven Harper", "physician": "Mousa", "no_shows": 0, "total_visits": 8, "confirmed": True, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "Low"},
    "M099": {"name": "Yungfei Wang", "physician": "Mousa", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Low", "new_patient": True, "no_show_risk_flag": "Low"},
    # High no-show / multiple-reschedule patients
    "M074": {"name": "James Murphy", "physician": "Mousa", "no_shows": 2, "total_visits": 6, "confirmed": False, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "High"},
    "M079": {"name": "Thomas Bradley", "physician": "Mousa", "no_shows": 3, "total_visits": 8, "confirmed": False, "complexity": "Low", "new_patient": False, "no_show_risk_flag": "High"},
    "M080": {"name": "Kevin Washington", "physician": "Mousa", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "High", "new_patient": True, "no_show_risk_flag": "High"},
    "M092": {"name": "Carlos Mendez", "physician": "Mousa", "no_shows": 1, "total_visits": 5, "confirmed": False, "complexity": "Medium", "new_patient": False, "no_show_risk_flag": "High"},
    "M093": {"name": "Anthony DeLuca", "physician": "Mousa", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Medium", "new_patient": True, "no_show_risk_flag": "High"},
    # Frail elderly + cardiac transplant evaluation
    "M083": {"name": "Jennifer Walsh", "physician": "Mousa", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Medium", "new_patient": True, "no_show_risk_flag": "Low"},
    "M090": {"name": "Winnie Lam", "physician": "Mousa", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "High", "new_patient": True, "no_show_risk_flag": "Low"},
    "M091": {"name": "Florence Yang", "physician": "Mousa", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Medium", "new_patient": True, "no_show_risk_flag": "Low"},
    "M095": {"name": "Keiko Yamamoto", "physician": "Mousa", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "High", "new_patient": True, "no_show_risk_flag": "Low"},
    # Insurance pending
    "M085": {"name": "Rachel Morris", "physician": "Mousa", "no_shows": 0, "total_visits": 4, "confirmed": True, "complexity": "Medium", "new_patient": False, "no_show_risk_flag": "Medium"},
    "M098": {"name": "Natalie Robinson", "physician": "Mousa", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Low", "new_patient": True, "no_show_risk_flag": "Low"},
    # Translator (Vietnamese)
    "M077": {"name": "Nguyen Thanh", "physician": "Mousa", "no_shows": 0, "total_visits": 0, "confirmed": True, "complexity": "Low", "new_patient": True, "no_show_risk_flag": "Low"},
}


def get_noshow_likelihood(patient_id: str) -> dict:
    """
    Calculate no-show likelihood percentage for a patient.

    Scoring model (mock):
        Base rate         = (historical no-shows / total visits) * 100
        +15% if unconfirmed
        +10% if new patient with no visit history
        -5%  if high-complexity (patients tend to keep critical appts)
        Clamped to 0-100

    Returns:
        dict with keys:
            patient_id, patient_name, physician,
            no_shows, total_visits, historical_rate,
            confirmed, adjustments (list[str]),
            likelihood_pct, risk_tier ("Low" | "Medium" | "High")
    """
    patient_id = patient_id.strip().upper()
    
    print(f"XXXXX Calculating no-show likelihood for patient {patient_id}... XXXXX")
    
    if patient_id not in PATIENT_DATA:
        return {
            "patient_id": patient_id,
            "error": f"Patient {patient_id} not found in records.",
        }

    p = PATIENT_DATA[patient_id]

    # Historical no-show rate
    if p["total_visits"] > 0:
        base_rate = (p["no_shows"] / p["total_visits"]) * 100
    else:
        base_rate = 20.0  # default for patients with no visit history

    adjustments = []
    adjusted = base_rate

    # Unconfirmed appointment adds risk
    if not p["confirmed"]:
        adjusted += 15
        adjustments.append("+15% unconfirmed appointment")

    # New patients with no history
    if p["new_patient"] and p["total_visits"] == 0:
        adjusted += 10
        adjustments.append("+10% new patient, no visit history")

    # High-complexity patients tend to keep appointments
    if p["complexity"] == "High":
        adjusted -= 5
        adjustments.append("-5% high-complexity (motivation bias)")

    # Clamp
    adjusted = max(0.0, min(100.0, round(adjusted, 1)))

    # Risk tier
    if adjusted < 15:
        tier = "Low"
    elif adjusted < 35:
        tier = "Medium"
    else:
        tier = "High"

    return {
        "patient_id": patient_id,
        "patient_name": p["name"],
        "physician": p["physician"],
        "no_shows": p["no_shows"],
        "total_visits": p["total_visits"],
        "historical_rate_pct": round(base_rate, 1),
        "confirmed": p["confirmed"],
        "adjustments": adjustments,
        "likelihood_pct": adjusted,
        "risk_tier": tier,
    }


# ---------------------------------------------------------------------------
# Quick self-test
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    for pid in ["R001", "R013", "R016", "E025", "M020", "UNKNOWN"]:
        result = get_noshow_likelihood(pid)
        if "error" in result:
            print(f"{pid}: {result['error']}")
        else:
            print(
                f"{pid} ({result['patient_name']}): "
                f"{result['likelihood_pct']}% — {result['risk_tier']} risk "
                f"(base {result['historical_rate_pct']}%, adj: {result['adjustments']})"
            )
