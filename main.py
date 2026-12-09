"""Famous last words before prod breaks.

A one line entry for the make.fun competition
u-bryanphan-famous-last-words-before-prod-breaks-be7d0a01.

The program writes a single famous last words line to
/output/entry.txt. The line is fixed, deterministic, and
checked against the competition gate before it is written.
"""

from pathlib import Path


ENTRY_TEXT = (
    "I already fixed the bug, refactored auth, and rewrote "
    "the migration. Deploying all three at once so we only "
    "break prod once."
)


def entry_text() -> str:
    """Return the competition entry line."""
    return ENTRY_TEXT


def validate_entry(text: str) -> str:
    """Validate one entry line against the competition gate.

    The gate requires UTF-8 text, between 1 and 140
    characters, exactly one line, and not whitespace only.
    """
    encoded = text.encode("utf-8")
    decoded = encoded.decode("utf-8")
    assert decoded == text
    assert 1 <= len(text) <= 140
    assert "\n" not in text and "\r" not in text
    assert text.strip() != ""
    return text


def write_entry(output_dir: Path | str = "/output") -> Path:
    """Write the validated entry line to entry.txt."""
    text = validate_entry(entry_text())
    directory = Path(output_dir)
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return target


def main() -> None:
    """Run the entry writer."""
    target = write_entry()
    print(f"Wrote {target} ({len(entry_text())} characters)")


if __name__ == "__main__":
    main()
