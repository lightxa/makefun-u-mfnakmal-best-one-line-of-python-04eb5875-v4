"""Best one line of Python: Levenshtein closest word."""
from pathlib import Path

TEXT = "lev=lambda a,b:len(b)if not a else len(a)if not b else min(lev(a[1:],b)+1,lev(a,b[1:])+1,lev(a[1:],b[1:])+(a[0]!=b[0]));print(min(['kitten','sitting','mitten','bitten'],key=lambda w:lev('kiten',w)))"

def main():
    Path("/output").mkdir(parents=True, exist_ok=True)
    with Path("/output/entry.txt").open("w", encoding="utf-8") as f:
        if not 1 <= len(TEXT) <= 500:
            raise ValueError("entry text length out of range")
        f.write(TEXT)
        print(f"Wrote {len(TEXT)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()

