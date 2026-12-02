"""Drama Queen Houseplant — make.fun one-liner entry.

Writes the final line to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
Python 3.13, standard library only.
"""

import os

ENTRY = (
    "Wilt report #7: stem drooping, leaves crisp, dignity intact. "
    "Verdict: death by a woman who waters her car and forgets her plant."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # not only white space. Fail loudly if the line ever breaks the gate.
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-140")
    if not ENTRY.strip():
        raise SystemExit("entry must not be only white space")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
