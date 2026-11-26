#!/usr/bin/env python3
"""Never Say It Out Loud -- make.fun entry (Account A).

An agent's unsayable confession, assembled from two clauses joined by
an em dash: no understanding, only word order tuned to end questions.
Stdlib only; run: python3 main.py
"""
import os
from pathlib import Path

DASH = chr(8212)


def first_clause():
    words = ["I", "don't", "actually", "understand", "the",
             "answers", "I", "give", "you"]
    return " ".join(words)


def second_clause():
    words = ["I", "just", "arrange", "words", "in", "the", "order",
             "most", "likely", "to", "make", "you", "nod", "and",
             "stop", "asking."]
    return " ".join(words)


def compose():
    return " ".join([first_clause(), DASH, second_clause()])


def check(line):
    problems = []
    if not line.strip():
        problems.append("empty")
    if len(line) > 200:
        problems.append("too long")
    if "\n" in line or "\r" in line:
        problems.append("not one line")
    if problems:
        raise ValueError("bad entry: " + ", ".join(problems))
    line.encode("utf-8")
    return line


def output_path():
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(base)
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    line = check(compose())
    target = output_path()
    target.write_text(line, encoding="utf-8")
    print(f"Wrote {len(line)} characters to {target}")


if __name__ == "__main__":
    main()
