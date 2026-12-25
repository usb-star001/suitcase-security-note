"""One line from your suitcase after the trip.

Writes the entry line to /output/entry.txt when that directory is
available (the grader), otherwise to ./output/entry.txt for local runs.
"""

import os

LINE = (
    "Security left a note inside me on Tuesday; since we got home, "
    "it's the only thing anyone has taken out."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    assert 1 <= len(LINE) <= 160, "entry line must be 1-160 characters"
    assert "\n" not in LINE, "entry must be a single line"
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
