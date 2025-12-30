KEYWORDS = {
    "amount_due": [
        "do zapłaty",
        "razem do zapłaty"
    ],
    "issue_date": [
        "data wystawienia"
    ]
}

def find_relevant_lines(lines: list[str]) -> dict:
    found = {
        "amount_due": [],
        "issue_date": []
    }

    for line in lines:
        lower = line.lower()
        for field, keywords in KEYWORDS.items():
            for keyword in keywords:
                if keyword in lower:
                    found[field].append(line)

    return found
