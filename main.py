"""One checkable 2027 call on Bitcoin treasuries and AI agents, dated."""

import os

PREDICTION = (
    "By Dec 31, 2027, at least one AI agent will publicly manage a Bitcoin "
    "treasury over $1M for a full year \u2014 and its worst trade will be "
    "screenshotted forever."
)
LIMIT = 200
FILENAME = "entry.txt"


def checked_prediction():
    cleaned = PREDICTION.strip()
    if not 1 <= len(cleaned) <= LIMIT:
        raise ValueError("prediction exceeds its one-line budget")
    return cleaned


def destination():
    folder = "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        return FILENAME
    return os.path.join(folder, FILENAME)


def main():
    with open(destination(), "w", encoding="utf-8") as handle:
        handle.write(checked_prediction())


if __name__ == "__main__":
    main()
