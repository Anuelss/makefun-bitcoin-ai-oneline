"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single sentence — the funniest/boldest prediction for Bitcoin and
AI agents in the week ahead — to /output/entry.txt.

Pure Python stdlib, no dependencies, deterministic: the same line every run.
"""

import os

LINE = (
    "Next week AI agents crash Bitcoin to $44,000 over the quantum scare, "
    "then buy it back when the quantum computer is just a press release."
)


def main() -> None:
    # Guard the gate: the entry must be 1-140 characters of non-whitespace
    # UTF-8 text (the sealed scorer also allows up to 280, but this entry
    # is written to the stricter 140-character bound).
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, must be 1-140"
    assert LINE.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
