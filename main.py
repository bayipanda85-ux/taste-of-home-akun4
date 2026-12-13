"""Taste of Home: One Line, One Trick.

Writes a single English line (1-200 characters) to /output/entry.txt:
one specific home-cooking trick, named with its dish and situation.
Deterministic, no network, no input files.
"""

import os

# The trick in three parts: the move, what it does, why it feels like home.
# Each part can be swapped through the environment so the same little
# program can plate a different trick; defaults are the entered line.
MOVE = os.environ.get(
    "ENTRY_MOVE",
    "Stir a spoonful of peanut butter into steaming weeknight tomato soup "
    "off the heat",
)
EFFECT = os.environ.get(
    "ENTRY_EFFECT", "the acid softens, the broth turns glossy and silky"
)
PAYOFF = os.environ.get(
    "ENTRY_PAYOFF", "everyone asks what Grandma changed"
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 200


def build_line() -> str:
    """Compose the one-line trick from its three parts."""
    return f"{MOVE}; {EFFECT}, and {PAYOFF}."


def validate(line: str) -> list[str]:
    """Gate rules: one non-blank line, 1-200 characters, clean UTF-8."""
    problems = []
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        problems.append(f"line is {len(line)} chars, outside {MIN_CHARS}-{MAX_CHARS}")
    if not line.strip():
        problems.append("line is blank")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    if any(ord(ch) < 32 for ch in line):
        problems.append("line contains control characters")
    line.encode("utf-8")
    return problems


def main() -> None:
    line = build_line()
    problems = validate(line)
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
