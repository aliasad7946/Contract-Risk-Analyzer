# utils/clause_detector.py

CLAUSES = {
    "Confidentiality": [
        "confidential",
        "non-disclosure",
        "proprietary information"
    ],

    "Termination": [
        "termination",
        "terminate",
        "breach"
    ],

    "Indemnification": [
        "indemnify",
        "indemnification",
        "hold harmless"
    ],

    "Limitation of Liability": [
        "limitation of liability",
        "liable",
        "liability"
    ],

    "Force Majeure": [
        "force majeure",
        "acts of god"
    ],

    "Governing Law": [
        "governing law",
        "laws of"
    ],

    "Arbitration": [
        "arbitration",
        "arbitrator"
    ],

    "Jurisdiction": [
        "jurisdiction",
        "court"
    ],

    "Assignment": [
        "assignment",
        "assign"
    ],

    "Payment Terms": [
        "payment",
        "invoice",
        "fees"
    ],

    "Warranty": [
        "warranty",
        "guarantee"
    ],

    "Intellectual Property": [
        "intellectual property",
        "copyright",
        "patent",
        "trademark"
    ],

    "Data Privacy": [
        "data protection",
        "privacy",
        "personal data"
    ],

    "Compliance": [
        "compliance",
        "regulation",
        "lawful"
    ],

    "Audit Rights": [
        "audit",
        "inspection"
    ],

    "Renewal": [
        "renewal",
        "renew"
    ],

    "Exclusivity": [
        "exclusive",
        "exclusivity"
    ],

    "Non-Compete": [
        "non compete",
        "non-compete"
    ]
}

def detect_clauses(text):

    text = text.lower()

    detected = {}

    for clause, keywords in CLAUSES.items():

        found = any(keyword in text for keyword in keywords)

        detected[clause] = found

    return detected