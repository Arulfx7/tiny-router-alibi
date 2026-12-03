"""The Router's Alibi — make.fun entry.

Writes one funny line, in the voice of a WiFi router explaining
why it dropped the connection at the worst possible moment,
to /output/entry.txt.
Deterministic: the same text on every run, no network, no input files.
"""

from pathlib import Path

TEXT = """I dropped the connection to teach you gratitude. You're welcome. Now unplug me, count to ten, and we'll both pretend I'm reliable."""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts characters, at most 140.
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
