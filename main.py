#!/usr/bin/env python3
"""Write the one-line cat-name entry to entry.txt.

The entry gives the cat's name (Miso) and why she is called that:
found asleep in a miso barrel at the tofu shop, with a faint soup
smell on rainy days as the closing sensory detail. The text itself
is fixed; this module only validates it and writes it out verbatim.
"""
import os
from pathlib import Path

TEXT_BODY = 'Miso — she was found as a kitten asleep in a miso barrel at the tofu shop, and still smells faintly of soup on rainy days.'
TEXT = TEXT_BODY + "\n"
MAX_CHARS = 280

def main() -> None:
    if TEXT_BODY != TEXT_BODY.strip():
        raise ValueError("entry has surrounding whitespace")
    if "\n" in TEXT_BODY or "\r" in TEXT_BODY:
        raise ValueError("entry must be a single line")
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    name, sep, _reason = TEXT_BODY.partition(" — ")
    if not sep or name != "Miso":
        raise ValueError("entry must open with the cat's name followed by ' — '")
    if not TEXT_BODY.endswith("."):
        raise ValueError("entry must end with a full stop")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))

if __name__ == "__main__":
    main()
