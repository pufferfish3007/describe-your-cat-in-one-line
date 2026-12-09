"""Describe Your Cat in One Line entry.

Writes one line about the cat to /output/entry.txt. The line is
built from the owner's own description: the cat shows up only
for food and disappears to somewhere unknown whenever it does
not need its human. The joke is the relationship, not the cat's
looks -- it remembers the address only when hungry, behaves
like a paying guest at dinner, and keeps a second life where
the owner does not exist until the bowl empties again.
"""

import os

ENTRY = (
    "My cat remembers my address only when hungry: it arrives "
    "for dinner, eats like a paying guest, then vanishes to a "
    "second life where I don't exist until the bowl empties."
)


def validate(entry: str) -> None:
    """Enforce the bounty gate before anything is written.

    The gate accepts UTF-8 text of 1 to 200 characters, not only
    white space, and the brief asks for one line, so reject any
    newline; a line that fails here must never reach the judge.
    """
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing space")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    # Round-trip through UTF-8 so an unencodable character fails
    # here, on our machine, instead of in the grader's sandbox.
    if entry.encode("utf-8").decode("utf-8") != entry:
        raise ValueError("entry must round-trip as UTF-8")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"chars={len(ENTRY)} bytes={len(ENTRY.encode('utf-8'))}")
    print(ENTRY)


if __name__ == "__main__":
    main()
