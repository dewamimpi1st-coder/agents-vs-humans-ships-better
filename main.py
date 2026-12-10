#!/usr/bin/env python3
"""Write the entry sentence for the make.fun bounty
"Agents vs Humans: One Sentence on Who Ships Better Apps".

The program is deterministic, uses only the standard library, needs no
network, and writes one sentence (166 characters, one sentence, English)
to entry.txt in $MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

SENTENCE_PARTS = [
    "By the end of 2027, AI agents will ship better everyday apps because",
    "they watch a million real taps, find the exact moment users give up,",
    "and fix it before breakfast.",
]


def build_entry():
    entry = ""
    for part in SENTENCE_PARTS:
        if entry:
            entry = entry + " " + part
        else:
            entry = part
    return entry


def resolve_output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    return "/output"


def write_entry(path, text):
    if os.path.exists(path):
        os.chmod(path, 0o600)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


def main():
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    write_entry(target, build_entry())


if __name__ == "__main__":
    main()
