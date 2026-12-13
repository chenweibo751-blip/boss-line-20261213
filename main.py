#!/usr/bin/env python3
"""Write the one line to a boss that would never be sent.

Names the exact moment: the 2 a.m. deck, final_v7_REAL, the stolen weekend.
"""
import os
from pathlib import Path

ENTRY = ("Thanks for presenting my 2 a.m. deck as your quick draft \u2014 next time "
         "rename final_v7_REAL before you put your name on my weekend.")

def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    grader = Path("/output")
    if grader.is_dir() and os.access(grader, os.W_OK):
        return grader
    return Path(__file__).resolve().parent / "output"

def main():
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 200, len(text)
    dest = output_dir()
    dest.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(dest, 0o755)
    except OSError:
        pass
    target = dest / "entry.txt"
    target.write_text(text, encoding="utf-8")
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(text)} chars)")

if __name__ == "__main__":
    main()
