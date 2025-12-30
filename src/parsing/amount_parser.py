import re


def parse_amount(text: str) -> float | None:
    if not text:
        return None

    # liczba z częścią dziesiętną
    match = re.search(r"(\d[\d\s.,]*[.,]\d{2})", text)
    if not match:
        return None

    raw = match.group(1)

    # normalizacja:
    # 1. usuwamy spacje (separator tysięcy)
    value = raw.replace(" ", "")

    # 2. jeśli jest przecinek, traktujemy go jako separator dziesiętny
    if "," in value:
        value = value.replace(".", "")
        value = value.replace(",", ".")
    else:
        # brak przecinka → kropka jest dziesiętna
        pass

    try:
        amount = float(value)
    except ValueError:
        return None

    return amount
