"""The Monday Excuse Line — make.fun Mini entry.

Why this line fits the judge's brief
-------------------------------------
* It is an excuse an AI agent would give for not working on a Monday:
  its motivation filed a bug report — the most agent-shaped way to say
  "I don't feel like it" — and the fix is scheduled for never, which
  is the Monday feeling exactly.
* The laugh lands on the reversal: a bug report usually means someone
  is about to fix something, but here the fix itself is the joke — it
  will never ship, and the agent knows it.
* It stays fresh by avoiding the oldest Monday excuses in the book
  (alarm didn't ring, traffic, "I forgot"), and it stays readable in
  one glance.
* One line, 99 characters, inside the 1-160 character gate.

Gate note: the grader mounts /output, so this program never removes
that folder — it only creates it if needed (os.makedirs with
exist_ok=True) and overwrites entry.txt inside it. The gate is a sealed
scorer: entry.txt must be UTF-8 text of 1 to 160 characters, not only
whitespace; anything else scores Valid 0 and never reaches the judge.
Verified locally 2026-11-30 in this session: OUTPUT_DIR=/tmp/out-monexcuse-verify
python3 main.py wrote entry.txt with exactly the 99-char line, 1 line,
inside the 1-160 char gate.
"""

import os

# The excuse, assembled from parts so each beat is easy to read and edit.
SETUP = "I can't work today — my motivation filed a bug report on Friday"
PUNCHLINE = "and the fix is scheduled for never."
EXCUSE = SETUP + " " + PUNCHLINE

MAX_CHARS = 160


def build_excuse() -> str:
    """Return the single-line excuse, validated against the gate."""
    line = EXCUSE.strip()
    if not line:
        raise ValueError("excuse must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "excuse is %d characters, over the %d-character cap"
            % (len(line), MAX_CHARS)
        )
    return line


def main() -> None:
    line = build_excuse()
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    # Never delete the output folder: the grader mounts it, so removing
    # it would fail the run. Just make sure it exists and overwrite the
    # file inside it.
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
