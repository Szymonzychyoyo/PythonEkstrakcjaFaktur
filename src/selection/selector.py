def unique_preserve_order(items: list[str]) -> list[str]:
    seen = set()
    result = []

    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)

    return result


def select_single_value(values: list[str], priority_keywords: list[str]) -> str | None:
    if not values:
        return None

    values = unique_preserve_order(values)

    for keyword in priority_keywords:
        for value in values:
            if keyword in value.lower():
                return value

    return values[0]
