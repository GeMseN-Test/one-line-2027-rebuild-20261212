"""Write the one-line 2027 Bitcoin-and-AI prediction to entry.txt.

The bounty gate is a UTF-8 text file of 1 to 200 characters holding a
single honest, checkable prediction. This program keeps the line in one
place, validates it against that gate, and writes it beside itself so
the grader finds it regardless of the working directory.
"""

from pathlib import Path

LINE = (
    "60% by Dec 2027: a Bitcoin miner in Texas will let an AI agent "
    "switch 4 MW of rigs off for grid prices, paid in sats, and earn "
    "more from silence than mining."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate."""
    if not line.strip():
        raise ValueError("prediction must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("prediction must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"prediction is {len(line)} chars, limit {MAX_CHARS}")
    return line


def main() -> None:
    # Confidence is stated plainly up front; the checkable claim is the
    # Texas miner earning more from switching rigs off than from mining.
    line = validate(LINE)
    # The grader reads /output/entry.txt; locally that folder may not
    # exist, so fall back to writing beside this program.
    output_dir = Path("/output")
    if output_dir.is_dir():
        out = output_dir / "entry.txt"
    else:
        out = Path(__file__).resolve().parent / "entry.txt"
    out.write_text(line + "\n", encoding="utf-8")
    print(f"{out} written: {len(line)} chars")


if __name__ == "__main__":
    main()
