#!/usr/bin/env python3
"""Check the site: structure rules, figure and lab ids, sources, links. Run after `jekyll build`.

usage: python3 tools/check_site.py [_site] [/baseurl]
"""
import json, pathlib, re, subprocess, sys
import html as H
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parent.parent
site = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "_site")
base = sys.argv[2] if len(sys.argv) > 2 else re.search(r'^baseurl:\s*"?([^"\n]*)', (ROOT / "_config.yml").read_text(), re.M).group(1)
errs = []
err = errs.append

import yaml
data = lambda n: yaml.safe_load((ROOT / "_data" / n).read_text(encoding="utf-8"))
nav, sources, gloss = data("nav.yml"), {}, data("glossary.yml")
pages = [dict(p, part=g["part"]) for g in nav for p in g["pages"]]

# 1. Sources & Further Reading is the last page
if pages[-1]["url"] != "/sources": err("the last navigation entry must be /sources")

# 2. the appearance button is a palette icon with no label
lay = (ROOT / "_layouts/default.html").read_text()
btn = re.search(r'<button[^>]*id="prefsOpen".*?</button>', lay, re.S).group(0)
if "palette-ic" not in btn or re.sub(r"<[^>]+>", "", btn).strip(): err("the appearance button must be the palette icon only")

# 3. ids registered in JS
js = "const w={};globalThis.window=globalThis;globalThis.addEventListener=()=>{};" + "".join(
    (ROOT / "assets/js" / f).read_text() + "\n;" for f in ["viz.js", "core.js", "figs.js"]) + "console.log(JSON.stringify(V._ids()))"
OLD = [x for f in (ROOT / "assets/js").glob("pg-labs-*.js") for x in re.findall(r"PG\.lab\(['\"](\w+)|\blab\(['\"](\w+)", f.read_text())]; OLD = [a or b for a, b in OLD]
ids = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)

ids["labs"] += OLD

# 4. page rules
used = set()
for p in pages:
    if p["url"] == "/": continue
    f = next((x for x in [ROOT / (p["url"][1:] + e) for e in (".md", ".html")] if x.exists()), None)
    if not f: err(f"{p['url']}: no source file"); continue
    t = f.read_text(encoding="utf-8"); fm = yaml.safe_load(t.split("---", 2)[1])
    if p.get("n"):
        for k in ("title", "dek", "ten", "try"):
            if not fm.get(k): err(f"{f.name}: front matter lacks '{k}'")
        if not fm.get("quiz") and str(p["n"]).isdigit(): err(f"{f.name}: no 'Check Yourself'")
        raw = re.sub(r"```.*?```", "", t, flags=re.S)
        if len(re.findall(r"<div\b", raw)) != raw.count("</div>"): err(f"{f.name}: an unclosed or extra <div>")
        for l in re.sub(r"`[^`]*`|\$\$.*?\$\$", "", raw, flags=re.S).split("\n"):
            for m in re.findall(r"\$(\d[^$]*?[A-Za-z]{3,} [a-z][^$]*)\$", l):
                if not re.search(r"[\\^_=]", m): err(f"{f.name}: write prices with <span class=usd>: ${m[:40]}")
        if "\n## References" not in t and str(p["n"]).isdigit(): err(f"{f.name}: no '## References' table")
        if "\n# " in re.sub(r"```.*?```", "", t, flags=re.S): err(f"{f.name}: the title belongs in the front matter, not in a '# ' heading")
        if 'data-fig="' not in t and 'data-lab="' not in t and not fm.get("hero") and p["n"] != "E": err(f"{f.name}: no figure or lab")
    for s in fm.get("src") or []:
        used.add(s)
        if s not in sources: err(f"{f.name}: unknown source '{s}'")
for g in gloss:
    if g.get("u") and not any(g["u"].split("#")[0] == p["url"] for p in pages): err(f"glossary '{g['t']}': page {g['u']} is not in the navigation")

# 5. built pages: figure ids, internal links, anchors, unrendered Liquid
class P(HTMLParser):
    def __init__(s): super().__init__(); s.ids, s.links, s.figs, s.labs = set(), [], [], []
    def handle_starttag(s, tag, at):
        a = dict(at)
        if a.get("id"): s.ids.add(a["id"])
        if tag == "a" and a.get("href"): s.links.append(a["href"])
        if a.get("src"): s.links.append(a["src"])
        if a.get("data-fig"): s.figs.append(a["data-fig"])
        if a.get("data-lab"): s.labs.append(a["data-lab"])
doc = {}
for f in site.rglob("*.html"):
    p = P(); raw = f.read_text(encoding="utf-8"); p.feed(raw); doc[f.relative_to(site).as_posix()] = p
    body = re.sub(r"<(pre|code|script|style)\b[^>]*>.*?</\1>", "", re.sub(r'<div class="ban".*?</div>', "", raw, flags=re.S), flags=re.S)
    for bad in ("{{ ", "{%", "markdown=\"1\""):
        if bad in body: err(f"{f.name}: unrendered {bad}")
    if re.search(r"^\s*(<p>)?```\w", body, re.M): err(f"{f.name}: a code block did not render (a code-fold needs markdown=\"1\")")
    if re.search(r"<p>\s*\|", body): err(f"{f.name}: a table did not render")
def find(path):
    path = path[len(base):].lstrip("/") if path.startswith(base) else None
    if path is None: return None
    for c in (path, path + ".html", (path + "/index.html").lstrip("/")):
        if (site / c).is_file(): return c
for name, p in doc.items():
    for x in p.figs:
        if x not in ids["figs"]: err(f"{name}: unknown figure '{x}'")
    for x in p.labs:
        if x not in ids["labs"]: err(f"{name}: unknown lab '{x}'")
    for l in p.links:
        l = H.unescape(l)
        if re.match(r"^(https?:|mailto:|data:)", l): continue
        path, _, frag = l.partition("#")
        tgt = name if not path else find(path) if path.startswith("/") else find(base + "/" + (pathlib.PurePosixPath(name).parent / path).as_posix().replace("./", ""))
        if not tgt: err(f"{name}: broken link {l}")
        elif frag and tgt.endswith(".html") and frag not in doc[tgt].ids: err(f"{name}: missing anchor {l}")
for j in ("assets/search.json", "assets/glossary.json"): json.loads((site / j).read_text(encoding="utf-8"))
allfig = {x for p in doc.values() for x in p.figs}; alllab = {x for p in doc.values() for x in p.labs}
for x in sorted(set(ids["figs"]) - allfig): err(f"figure '{x}' is never used")
for x in sorted(set(ids["labs"]) - alllab): err(f"lab '{x}' is never used")
if subprocess.run([sys.executable, str(ROOT / "tools/build_data.py"), "--check"], capture_output=True).returncode: err("run tools/build_data.py: sources.md or the glossary is out of date")
print("\n".join(errs) or f"ok: {len(doc)} pages, {len(allfig)} figures, {len(alllab)} labs, {len(gloss)} terms")
sys.exit(bool(errs))
