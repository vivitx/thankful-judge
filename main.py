"""Entry for make.fun bounty "Make the AI judge feel thankful".

Reads entry.txt, validates it (UTF-8, 1-1000 chars, not whitespace-only),
and writes it unchanged to the output directory (MAKEFUN_OUTPUT_DIR,
or /output by default).
"""

import hashlib
import os
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.txt"


def load_entry() -> str:
    text = SOURCE.read_text(encoding="utf-8")
    if not text.strip():
        raise ValueError("entry.txt is empty or whitespace-only")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 chars, got {len(text)}")
    return text


def md5_of(text: str) -> str:
    return hashlib.md5(text.encode("utf-8")).hexdigest()


def main() -> None:
    text = load_entry()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    # Integrity check: what was written must round-trip byte-identically.
    written = out_path.read_text(encoding="utf-8")
    if written != text or md5_of(written) != md5_of(text):
        raise ValueError("output does not match entry.txt")
    print(f"wrote {len(text)} chars to {out_path} (md5 {md5_of(text)})")


if __name__ == "__main__":
    main()
