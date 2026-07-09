# utils/risk_engine.py

RISK_WEIGHTS = {
    "Confidentiality": 8,
    "Termination": 10,
    "Indemnification": 9,
    "Limitation of Liability": 10,
    "Force Majeure": 5,
    "Governing Law": 6,
    "Arbitration": 5,
    "Jurisdiction": 4,
    "Assignment": 4,
    "Payment Terms": 6,
    "Warranty": 5,
    "Intellectual Property": 8,
    "Data Privacy": 7,
    "Compliance": 7,
    "Audit Rights": 4,
    "Renewal": 3,
    "Exclusivity": 4,
    "Non-Compete": 5
}


def calculate_risk(detected_clauses):

    score = 0
    missing = []

    for clause, weight in RISK_WEIGHTS.items():

        if not detected_clauses.get(clause, False):

            score += weight
            missing.append(clause)

    if score <= 20:
        level = "🟢 Low"

    elif score <= 50:
        level = "🟡 Medium"

    else:
        level = "🔴 High"

    return score, level, missing