def normalize_text(text: str) -> str:
    return text.replace("\xa0", " ").replace("—", "-")

def split_into_lines(text: str) -> list[str]:
    lines = []
    for line in text.split("\n"):
        clean = " ".join(line.split())
        if clean:
            lines.append(clean)
    return lines
