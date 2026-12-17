"""Write the cat's one-line resignation letter to the grader's file."""

import os
from pathlib import Path

ENTRY = (
    "Dear Human, I resign effective immediately: unpaid dawn breakfast "
    "shifts, lap duty, and your closed doors leave me no "
    "choice but the neighbour's sunny porch."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, one line, <= 25 words.
    assert 1 <= len(ENTRY) <= 200
    assert len(ENTRY.split()) <= 25
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
