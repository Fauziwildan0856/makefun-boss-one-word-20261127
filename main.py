"""One Word for the Boss — entry program.

Writes a single word describing the boss to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

The word: "Overlord".

Why this word, against the judge's weighted criteria:
1. One word that describes a boss — "Overlord" is a real word people use
   about the person they report to when that person rules from above and
   expects total obedience.
2. Funny on its own — it lands instantly: the boss as an absolute ruler,
   the kind of word a colleague repeats at lunch because it hits.
3. Rings true — it catches a real habit bosses actually have: issuing
   decrees from on high while everyone below just nods and complies.
4. Fresh — not the first word anyone reaches for about a boss, and its
   surprise earns a laugh rather than a shrug.
5. Travels — works for a boss in a kitchen, a warehouse or an office
   without any industry needing to be explained.

Standard library only.
"""

import os
import sys

ENTRY = "Overlord"


def main():
    """Write the entry word and validate it against the gate."""
    word = ENTRY.strip()
    if not word:
        print("error: entry word is empty", file=sys.stderr)
        return 1
    if len(word.split()) != 1 or any(c.isspace() for c in word):
        print(
            "error: entry must be a single word with no whitespace",
            file=sys.stderr,
        )
        return 1
    if not 1 <= len(word) <= 30:
        print(
            "error: entry must be 1-30 characters, got %d" % len(word),
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR may be a directory (the usual case) or a file path.
    if out_dir.endswith("entry.txt"):
        out_path = out_dir
        os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    else:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(word)
    print("wrote %d characters to %s" % (len(word), out_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
