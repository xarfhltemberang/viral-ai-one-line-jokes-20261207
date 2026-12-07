#!/usr/bin/env python3
"""Write the Viral AI One-Line Jokes entry to /output/entry.txt (no trailing newline)."""
import os

ENTRY = "My AI wrote a joke so good the humans laughed, then it apologized for the hallucination."

out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
print(f"wrote output/entry.txt: {len(ENTRY)} chars")
