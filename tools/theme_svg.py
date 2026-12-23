#!/usr/bin/env python3
"""Turn a matplotlib SVG into an include that takes its colours from the reader's theme.

    python3 tools/theme_svg.py in.svg …     # writes _includes/figs/<name>.svg

make_figures.py calls themed() on every chart it draws.
"""
import pathlib, re, sys
OUT = pathlib.Path(__file__).resolve().parent.parent / "_includes" / "figs"
MAP = {"#0d1117": "var(--surface)", "#30363d": "var(--rule)", "#f0f3f6": "var(--ink)", "#c9d1d9": "var(--ink-2)", "#9da7b3": "var(--ink-3)",
       "#34d399": "var(--c3)", "#67e8f9": "var(--c2)", "#fdba74": "var(--c4)", "#c4b5fd": "var(--c6)", "#f9a8d4": "var(--acc)", "#fde047": "var(--c4)", "#fca5a5": "var(--c5)", "#93c5fd": "var(--c1)", "#4ade80": "var(--c3)"}

def themed(svg, name):
    svg = svg[svg.index("<svg"):]
    svg = re.sub(r"<metadata>.*?</metadata>|<style.*?</style>|<!--.*?-->|<defs>\s*</defs>", "", svg, flags=re.S)
    svg = re.sub(r"#[0-9a-fA-F]{6}\b", lambda m: MAP.get(m[0].lower(), m[0]) if m[0].lower() in MAP else m[0], svg)
    svg = re.sub(r"""\bfont(-family)?: ([^;"]*?)(px|pt)? ?'?Inter'?[^;"]*""", lambda m: "font: " + m[2] + (m[3] or "") + " var(--f-ui)" if not m[1] else "font-family: var(--f-ui)", svg)
    svg = re.sub(r"\bid=\"([^\"]+)\"", rf'id="{name}-\1"', svg)
    svg = re.sub(r"url\(#([^)]+)\)", rf"url(#{name}-\1)", svg); svg = re.sub(r'xlink:href="#', f'xlink:href="#{name}-', svg)
    svg = re.sub(r'(<svg[^>]*?) width="[^"]*" height="[^"]*"', r'\1 class="mpl" aria-hidden="true"', svg, count=1)
    svg = re.sub(r"(\d+\.\d\d)\d+", r"\1", svg); svg = re.sub(r"\s*\n\s*", " ", svg)
    left = set(re.findall(r"#[0-9a-fA-F]{6}\b", svg))
    return svg.replace("> <", "><"), left

def write(svg, name):
    OUT.mkdir(parents=True, exist_ok=True); t, left = themed(svg, name); (OUT / f"{name}.svg").write_text(t + "\n", encoding="utf-8")
    if left: print(name, "keeps fixed colours", sorted(left))

if __name__ == "__main__":
    for f in map(pathlib.Path, sys.argv[1:]): write(f.read_text(encoding="utf-8"), f.stem)
