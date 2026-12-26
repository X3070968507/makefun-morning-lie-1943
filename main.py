"""Write the one-sentence morning lie to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "I tell myself I'll just check my phone while the kettle boils and then "
    "get up properly, as if the cold tea on the counter isn't already proof "
    "I said that yesterday."
)
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
