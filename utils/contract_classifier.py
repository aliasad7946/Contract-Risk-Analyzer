def detect_contract_type(text):

    text = text.lower()

    contract_types = {

        "Non-Disclosure Agreement (NDA)": [
            "confidential",
            "non-disclosure",
            "proprietary information",
            "recipient"
        ],

        "Employment Agreement": [
            "employee",
            "employer",
            "salary",
            "termination",
            "position"
        ],

        "Service Agreement": [
            "services",
            "service provider",
            "client",
            "scope of work"
        ],

        "Lease Agreement": [
            "tenant",
            "landlord",
            "lease",
            "rent"
        ],

        "Purchase Agreement": [
            "buyer",
            "seller",
            "purchase price",
            "closing"
        ],

        "Share Purchase Agreement": [
            "shares",
            "shareholder",
            "equity",
            "stock"
        ],

        "Licensing Agreement": [
            "license",
            "licensor",
            "licensee",
            "intellectual property"
        ]

    }

    scores = {}

    for contract, keywords in contract_types.items():

        score = 0

        for keyword in keywords:

            if keyword in text:
                score += 1

        scores[contract] = score

    best_match = max(scores, key=scores.get)

    if scores[best_match] == 0:
        return "Unknown Document"

    return best_match