#!/usr/bin/env python3
"""Every "What does this print?" in the front matter is run, and must print what the page says. python3 tools/check_quiz.py"""
import pathlib, subprocess, sys
import yaml
ROOT = pathlib.Path(__file__).resolve().parent.parent
n = bad = 0
for f in sorted(ROOT.glob("[0-9]*.md")):
    for q in yaml.safe_load(f.read_text(encoding="utf-8").split("---", 2)[1]).get("quiz") or []:
        if "c" not in q: continue
        n += 1; r = subprocess.run([sys.executable, "-c", q["c"]], capture_output=True, text=True, timeout=30)
        if r.stdout.rstrip("\n") != q["o"]: bad += 1; print(f.name, repr(q["c"][:60]), "printed", repr(r.stdout), r.stderr[-200:])
print(f"{n} questions run, {bad} wrong"); sys.exit(bool(bad))
