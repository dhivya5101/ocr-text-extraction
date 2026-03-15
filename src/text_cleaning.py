import re


def clean_text(text: str) -> str:
    """
    Clean OCR extracted text while preserving structure.
    """

    if not text:
        return ""

    text = re.sub(r"[^\x20-\x7E\n]", "", text)

    text = re.sub(r"[ ]{2,}", " ", text)

    text = re.sub(r"\n{3,}", "\n\n", text)

    lines = []
    for line in text.split("\n"):
        line = line.strip()

        if line:
            lines.append(line)

    return "\n".join(lines)