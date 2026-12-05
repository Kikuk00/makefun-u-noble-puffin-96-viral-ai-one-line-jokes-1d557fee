# Strategy — Viral AI One-Line Jokes

## The joke and the angle

The entry is one original line:

> I told my AI assistant to be more human — now it ghosts my emails, misses deadlines, and blames the Wi-Fi.

The angle is a setup that flips on itself: asking an AI to be *more human*
backfires, because "more human" turns out to mean worse at the job, not
better. The surprise is that the AI did exactly what it was told — and the
result is a co-worker everyone recognizes.

## How it fits the judge's criteria

- **Original one-line joke:** written for this entry, one line, setup and
  punchline in the same breath; not a copy or a rewording of a known joke.
- **Funnier overall / sharper surprise:** the twist is that the instruction
  succeeded in the worst possible way — the AI became human, and humanity
  is the bug.
- **Truer observation:** ghosting emails, missing deadlines, and blaming the
  Wi-Fi are three universally recognizable human flaws, stacked in one
  breath so the recognition hits three times.
- **Cleaner punchline:** tight wording, no setup beyond the first clause,
  no explanation after the punchline; it lands and stops.

## Gate compliance

- **Length:** 106 characters (108 bytes UTF-8, the em-dash is one
  multi-byte character), within the 1–280 character gate.
- **Format:** a single line of UTF-8 text, not only whitespace, ending with
  one trailing newline; `main.py` validates this before writing and
  re-validates the written file.
- **Deterministic:** a fixed string constant — no randomness, no network,
  no input files; two runs produce byte-identical output.
- **Runtime:** Python 3.13, standard library only (`os`); runs in the
  sandbox within the 60-second budget.
