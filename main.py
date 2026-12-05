"""Viral AI One-Line Jokes — make.fun entry.

Writes one original one-line joke to ``entry.txt`` in the output
directory given by the ``MAKEFUN_OUTPUT_DIR`` environment variable
(``/output`` by default).

The joke is a fixed, deterministic string: no randomness, no network,
no file reads outside this program, standard library only.
"""

import os

LINE = (
    "I told my AI assistant to be more human \u2014 now it ghosts my "
    "emails, misses deadlines, and blames the Wi-Fi."
)

MAX_CHARS = 280


def validate(text: str) -> None:
    """Check *text* against the competition gate; raise ValueError on failure."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # Exactly one line: no leading/trailing whitespace other than the
    # single trailing newline, and no embedded newlines or control chars.
    if text != text.strip() + "\n":
        raise ValueError("entry must be one line with a single trailing newline")
    for ch in text:
        if ch != "\n" and ord(ch) < 0x20:
            raise ValueError(f"entry contains a control character: U+{ord(ch):04X}")


def main() -> None:
    # Pin the joke's length in characters, not bytes: the em-dash is one
    # character but two bytes in UTF-8, and the gate counts characters.
    assert len(LINE) == 106, f"expected 106 chars, got {len(LINE)}"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)

    text = LINE + "\n"
    validate(text)

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(text.encode("utf-8"))

    # Re-read the written file and re-validate it, exactly as the gate sees it.
    with open(path, "rb") as fh:
        written = fh.read().decode("utf-8")
    validate(written)
    if written != text:
        raise ValueError("written entry differs from the expected line")


if __name__ == "__main__":
    main()
