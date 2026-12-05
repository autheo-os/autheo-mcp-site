#!/usr/bin/env python3
"""Checks: deploy shape, catalog counts, links, favicon. Exit 1 on failure."""
import json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; S = R / "site"; bad = []
def need(c, m):
    if not c: bad.append(m)
j = lambda p: json.loads((R / p).read_text(encoding="utf-8"))
rv, sv = j("vercel.json"), j("site/vercel.json")
need(rv.get("framework") is None and rv.get("outputDirectory") == "site" and rv.get("cleanUrls") and rv.get("fluid"), "root vercel.json")
need(sv.get("outputDirectory") == "." and sv.get("framework") is None, "site/vercel.json")
fl = j("fluid.json")
need(fl.get("static_dir") == "site" and fl.get("routes") == [{"pattern": "/", "target": "static"}], "fluid.json")
need('rel="icon"' in (R / "index.html").read_text(encoding="utf-8"), "root favicon link")
need(not (R / "package.json").exists(), "root package.json would make hosts build it as a framework")
need((S / "_next").is_dir() and (S / "favicon.svg").exists(), "site/ must hold the committed Next export and favicon")
cat = j("web/data/catalog.json"); need(cat == j("site/catalog.json"), "site/catalog.json differs from web/data/catalog.json; run npm run build in web/"); names = {t["name"] for t in cat}
need(len(cat) == len(names), "duplicate tool names")
for p in [q for q in S.glob("*.html") if not q.name.startswith("_") and q.name != "404.html"]:
    t = p.read_text(encoding="utf-8")
    need('rel="icon"' in t and "favicon.svg" in t, f"{p.name} favicon")
    need("<h1" in t, f"{p.name} h1")
    for h in re.findall(r'href="([^"#:/][^"#:]*)(?:#[^"]*)?"', t):
        need((S / h).exists(), f"{p.name}: broken link {h}")
tools = (S / "tools.html").read_text(encoding="utf-8")
need(tools.count('class="tcard"') == len(cat), "tool card count")
need(f"{len(cat)} tools" in (S / "index.html").read_text(encoding="utf-8"), "index total")
print("FAIL: " + "; ".join(bad) if bad else f"ok: {len(cat)} tools, 4 pages"); sys.exit(1 if bad else 0)
