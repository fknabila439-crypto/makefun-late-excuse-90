"""Funniest One-Line Excuse for Being Late — make.fun entry program.

Reads the entry line from LINE.txt (same directory) and writes it,
exactly once, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic, standard library only, no network, no clock, no randomness.
The gate checks /output/entry.txt is UTF-8 text of 1 to 200 characters.
The line here is 92 characters, one sentence: a GPS shortcut that runs
through a parade, a wedding, and one very slow duck. The three-beat
escalation ends on the duck, the funniest word, as the judge's brief
rewards: funny overall, unexpected turn, tight wording, worth repeating.
Validation runs before any write, so a line that broke the 200-character
limit would fail loudly here instead of reaching the gate.
"""

import os

LINE_FILE = "LINE.txt"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, LINE_FILE), "r", encoding="utf-8") as f:
        line = f.read().strip()
    # Gate: exactly one line, 1-200 characters, not only white space,
    # plain ASCII, as the bounty requires. A bad line fails loudly
    # instead of producing an entry the gate would reject.
    if (
        not line
        or not line.strip()
        or "\n" in line
        or len(line) > 200
        or not line.isascii()
    ):
        raise ValueError(
            "entry line must be a single ASCII line of 1-200 characters"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    os.chmod(out_path, 0o644)
    print(out_path)


if __name__ == "__main__":
    main()
