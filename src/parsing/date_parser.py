import re
from datetime import datetime, date


def parse_issue_date(text: str) -> date | None:

    if not text:
        return None

    match = re.search(r"(\d{2,4}[-.]\d{2}[-.]\d{2,4})", text)
    if not match:
        return None

    raw = match.group(1)

    for fmt in ("%d-%m-%Y", "%Y-%m-%d", "%d.%m.%Y"):
        try:
            return datetime.strptime(raw, fmt).date()
        except ValueError:
            continue

    return None
