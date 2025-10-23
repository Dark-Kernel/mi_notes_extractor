#!/usr/bin/env python3
import re
import json
from pathlib import Path

INPUT = Path("segmented_notes.txt")
OUTPUT = Path("notess.json")

text = INPUT.read_text(encoding="utf-8", errors="ignore")

# Split raw text into logical blocks using 3+ hyphens as separator
blocks = [b.strip() for b in re.split(r'-{3,}', text) if b.strip()]

notes = []
for block in blocks:
    lines = [l.strip() for l in block.splitlines() if l.strip()]
    if not lines:
        continue

    # Case 1: last line may end with 'z' → title
    title = None
    if lines[-1].endswith('z'):
        title = lines[-1].rstrip('z').strip()
        lines = lines[:-1]

    # Case 2: last remaining line ending with backtick → folder
    folder = None
    if lines and lines[-1].endswith('`'):
        folder = lines[-1].rstrip('`').strip()
        lines = lines[:-1]

    # Remaining lines → note body (may have duplicates)
    body = "\n".join(lines).strip()

    # Deduplicate if repeated twice
    half = len(lines) // 2
    if half > 0 and lines[:half] == lines[half:]:
        body = "\n".join(lines[:half]).strip()

    notes.append({
        "title": title or "",
        "folder": folder or "",
        "body": body
    })

OUTPUT.write_text(json.dumps(notes, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"{len(notes)} notes parsed → {OUTPUT}")

