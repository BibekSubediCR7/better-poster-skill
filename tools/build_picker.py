#!/usr/bin/env python3
"""Build the visual picker from the real templates and looks.json.

Run after changing any template or look:  python3 tools/build_picker.py
Writes better-poster/assets/picker.html (for the skill) and choose.html (for the website).
"""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
A = ROOT / "better-poster" / "assets"
layouts = json.loads((A / "layouts.json").read_text(encoding="utf-8"))
looks = json.loads((A / "looks.json").read_text(encoding="utf-8"))
FONTS = {"Lato": [400, 700, 900], "Inter": [300, 400, 600, 800], "Noto Sans": [400, 700, 800], "Oswald": [300, 500]}
for l in looks.values():
    for f, ws in ((l.get("head"), {l.get("w"), l.get("wb")}), (l.get("body"), {400, 700})):
        if f: FONTS[f] = sorted(set(FONTS.get(f, [])) | ws)
css = "".join(
    f"@font-face{{font-family:'{f}';font-weight:{w};font-display:swap;src:url(https://cdn.jsdelivr.net/npm/@fontsource/{s}/files/{s}-latin-{w}-normal.woff2) format('woff2')}}\n"
    for f, ws in FONTS.items() for s in [f.lower().replace(" ", "-")] for w in ws)
for k, l in layouts.items():
    t = (A / f"template-{k}.html").read_text(encoding="utf-8")
    style = re.search(r"<style>.*?</style>", t, re.S).group(0)
    style = re.sub(r"@page\s*\{[^}]*\}", "", style)
    main = re.sub(r"<!--.*?-->", "", re.search(r"<main.*?</main>", t, re.S).group(0), flags=re.S)
    l["html"] = re.sub(r"\n\s*", "\n", style + main)
safe = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")
out = (ROOT / "tools" / "picker.src.html").read_text(encoding="utf-8")
out = out.replace("/*FONTS*/", css).replace("/*FONTLIST*/", json.dumps(sorted(FONTS))).replace("/*TEMPLATES*/", safe(layouts)).replace("/*LOOKS*/", safe(looks))
for p in (A / "picker.html", ROOT / "choose.html"):
    p.write_text(out, encoding="utf-8")
    print(p.relative_to(ROOT), len(out) // 1024, "KB")
