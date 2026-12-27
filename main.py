"""Write the entry line for make.fun's "The Song on Repeat in Your Headphones the Longest".

Sandbox runs: python3 -P -s /bot/main.py  (read-only /bot, writable /output)
Writes /output/entry.txt: one line, 1-200 characters, UTF-8.
"""
import os

ENTRY_FILE = "entry.txt"
LINE = ("Nick Drake - 'Pink Moon': the piano enters alone at 0:09 and never leaves, "
        "the loop I played every winter morning while writing my thesis.")
assert 1 <= len(LINE) <= 200, len(LINE)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(out, ENTRY_FILE), "w", encoding="utf-8") as f:
    f.write(LINE)
