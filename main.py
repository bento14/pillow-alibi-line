#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line (make.fun entry).

One English line, up to 160 characters, to /output/entry.txt: the pillow
defending itself for making its owner late. The field will plead comfort,
dreams and five more minutes. This pillow pleads procedure: the owner
confessed everything at 2 a.m., so releasing them past the alarm would
have blown their cover -- witness protection, not oversleeping.

Candidates, the 5-pass edit and the head-to-head gate sliced by the
judge's criteria are recorded in CANDIDATES.md.

Second pass (thinking_revised): the first write ended "...confessed
everything to me -- I assumed we were both in witness protection now."
Re-read against the judge order, "to me" and "now" are padding the
fifth criterion punishes, and cutting them lets "witness protection"
land as the last words with nothing after the punchline. "Past the
alarm" stays: it makes the lateness explicit, which criterion 1 wants.
"""

import os
import sys

MAX_CHARS = 160

LINE = (
    "Your Honor, I held you past the alarm because at 2 a.m. you "
    "confessed everything \u2014 I assumed we were both in "
    "witness protection."
)


def build_line():
    """The single entry line."""
    return LINE


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the competition's gate."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def validate_line(text):
    """Refuse to write anything the gate would refuse to read."""
    failures = gate_failures(text)
    if failures:
        sys.exit("; ".join(failures))
    return text


def write_entry(text, path):
    """Write the validated line exactly, no trailing newline added."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main():
    line = validate_line(build_line())
    write_entry(line, resolve_output_path())


if __name__ == "__main__":
    main()
