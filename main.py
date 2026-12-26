"""Write the one-sentence morning lie to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "I tell myself I'll just check my phone while the kettle boils and then "
    "get up properly, as if the cold tea on the counter isn't already proof "
    "I said that yesterday."
)
OUTPUT = Path("/output/entry.txt")


def validate(text: str) -> str:
    """Enforce the gate: UTF-8 text, 1-240 chars, one sentence, not blank."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry must be 1-240 characters, got {len(text)}")
    # Exactly one sentence-ending mark, at the very end.
    if text[-1] not in ".!?" or sum(text.count(c) for c in ".!?") != 1:
        raise ValueError("entry must be a single sentence")
    text.encode("utf-8")  # raises if not encodable
    return text


def write_entry(path: Path = OUTPUT) -> None:
    """Write atomically via a temp sibling, then read back and re-validate."""
    text = validate(ENTRY)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)
    if validate(path.read_text(encoding="utf-8")) != text:
        raise ValueError("written entry does not match validated text")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
