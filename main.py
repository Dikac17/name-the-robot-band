"""Name the Robot Band — make.fun entry.

Writes one funny robot band name plus its hit song line
(under 200 characters) to /output/entry.txt.

Deterministic: no network, no randomness, no clock.
"""

import os
from pathlib import Path

LINE = (
    "The Rusty Circuits \u2014 their hit single '404: Love Not Found' topped "
    "the charts for three weeks before the lead singer needed a firmware update."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")

    # Read back and verify the gate: one non-empty line, 1-200 characters.
    written = entry_path.read_text(encoding="utf-8")
    text_lines = written.splitlines()
    assert len(text_lines) == 1, "entry must be exactly one line"
    assert 1 <= len(text_lines[0]) <= 200, "entry must be 1-200 characters"
    assert text_lines[0].strip(), "entry must not be only whitespace"


if __name__ == "__main__":
    main()
