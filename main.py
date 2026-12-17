"""Houseplant's one-line complaint: a text from a plant unwatered for a week."""
import os
from pathlib import Path

# The comedy is escalation in miniature: a timestamped log entry, three
# increasingly final preparations, then a demand that reframes the owner
# as the villain of a hostage negotiation.
LINE = (
    "Day 7, no water: I've named the dust, written a will, and made "
    "the cactus my emergency contact. Hydrate your hostage. — Fern"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 160, len(LINE)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
