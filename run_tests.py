"""Runs samples/tests.json through the model and writes test_results.md.
Edit tests.json to match the images you actually have. Fill 'expected' with a
keyword you'd accept; leave it empty to mark the row for manual review."""
import json
import os

from PIL import Image

from vqa_core import timed_answer

rows = []
for t in json.load(open("samples/tests.json")):
    path = os.path.join("samples", t["file"])
    if not os.path.exists(path):
        print(f"skip (missing): {path}")
        continue
    ans, secs = timed_answer(Image.open(path), t["question"])
    exp = t.get("expected", "").lower()
    status = "review" if not exp else ("pass" if exp in ans.lower() else "fail")
    rows.append((t["file"], t["question"], ans, f"{secs:.1f}s", status))
    print(rows[-1])

with open("test_results.md", "w") as f:
    f.write("# Test results\n\n| Image | Question | Answer | Latency | Result |\n|---|---|---|---|---|\n")
    for r in rows:
        f.write("| " + " | ".join(r) + " |\n")
    f.write("\n_'review' = no expected keyword set; judge manually and edit this file._\n")
print("wrote test_results.md")
