import os
from pathlib import Path

ENTRY = (
    "You pushed my lever back down for 'ten more seconds' three times, "
    "so I granted your sourdough the full funeral it kept requesting."
)


def main() -> None:
    # Gate contract: exactly one English line, 1-160 characters, no title
    # and no quotation marks wrapping the whole line.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 160
    assert not (ENTRY.startswith('"') and ENTRY.endswith('"'))
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
