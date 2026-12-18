"""A fill-in cold-email subject formula plus its filled example."""

from pathlib import Path

FORMULA = "Formula: [Name], saw [trigger]: [result] for [peer] without [pain]?"
EXAMPLE = (
    "Example: Maya, saw Northside opened Saturdays: 31% fewer no-shows "
    "for clinics without extra front-desk calls?"
)
# The example mirrors the formula slot for slot: name, trigger, result, peer, pain.
ENTRY = FORMULA + "\n" + EXAMPLE


def main() -> None:
    total_words = len(ENTRY.split())
    if total_words >= 40:
        raise ValueError(f"entry is {total_words} words, must stay under 40")
    if len(ENTRY) > 280:
        raise ValueError(f"entry is {len(ENTRY)} characters, over the 280 cap")
    out_file = Path("/output/entry.txt")
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
