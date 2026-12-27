import os

LINE = "Nick Drake - 'Pink Moon': the piano enters alone at 0:09 and never leaves, the loop I played every winter morning while writing my thesis."
assert 1 <= len(LINE) <= 200, len(LINE)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
