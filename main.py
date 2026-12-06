"""Best One Line of Python entry builder (variant 4).

The entry is a single line of Python that corrects a typo: it scores
four candidate words by Levenshtein edit distance from 'kiten' and
prints the closest one, 'kitten'.

Why this angle: the three earlier variants were a word-frequency chart
(v1), a bitwise Sierpinski triangle (varian2) and a Game of Life
simulation (varian3). This one is none of those: no ASCII art, no
stdin pipeline, no grid simulation. It is a real algorithm doing a
real job, a spell corrector in one expression. The surprise is the
recursive edit-distance lambda; the use is that a reader can paste
the lambda into their own code and correct any typo against any
word list. The countable details are the four candidates and the
winning distance of 1.

The line was executed with python3 before it was finalised and
prints 'kitten', as recorded in the build log.
"""

ENTRY = """lev=lambda a,b:len(b)if not a else len(a)if not b else min(lev(a[1:],b)+1,lev(a,b[1:])+1,lev(a[1:],b[1:])+(a[0]!=b[0]));print(min(['kitten','sitting','mitten','bitten'],key=lambda w:lev('kiten',w)))"""


import os


def main():
    """Validate the entry line and write it to /output/entry.txt."""
    text = ENTRY
    if not text.strip():
        raise SystemExit("entry is empty or only whitespace")
    if len(text) < 1 or len(text) > 500:
        raise SystemExit(f"entry length {len(text)} is outside 1-500 chars")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be exactly one line")
    compile(text, "<entry>", "exec")

    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out} ({len(text)} chars)")


if __name__ == "__main__":
    main()
