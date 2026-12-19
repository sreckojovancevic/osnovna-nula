#!/usr/bin/env python3
"""Pravi osnovna-nula.pdf: naslovna, 9 tabli stripa, priča i ograde (A4 položeno, Chrome bez ekrana)."""
import asyncio, os, glob, markdown
from playwright.async_api import async_playwright

D = os.path.dirname(os.path.abspath(__file__))
prica = open(os.path.join(D, "prica.md"), encoding="utf-8").read()
deo = prica.split("\n---\n", 1)[1]
price_md, ograde_md = deo.split("## Šta je fizika", 1)
telo_price = markdown.markdown(price_md)
ograde = markdown.markdown("## Šta je fizika" + ograde_md, extensions=["tables"])
table = sorted(glob.glob(os.path.join(D, "table", "*.svg")))
css = """
@page { size: A4 landscape; margin: 12mm; }
body { font-family: 'DejaVu Sans', sans-serif; color: #1f2430; margin: 0; }
.str { page-break-after: always; display: flex; align-items: center; justify-content: center; height: 182mm; }
.str img { max-height: 182mm; max-width: 100%; }
.naslov { flex-direction: column; text-align: center; background: #f7f3ea; }
.naslov h1 { font-size: 54pt; color: #6d28d9; margin: 0 0 6mm; letter-spacing: 2px; }
.naslov p { font-size: 14pt; margin: 2mm; }
.tekst { columns: 2; column-gap: 12mm; font-size: 10.5pt; line-height: 1.45; }
.tekst h3 { color: #6d28d9; margin: 3mm 0 1mm; break-after: avoid; }
h2 { color: #6d28d9; }
table { column-span: all; border-collapse: collapse; font-size: 9.5pt; margin-top: 3mm; }
td, th { border: 1px solid #9aa1ad; padding: 2mm 3mm; text-align: left; vertical-align: top; }
blockquote { font-style: italic; margin: 0; }
"""
uvod = markdown.markdown("\n".join(l for l in prica.split("\n---\n", 1)[0].splitlines() if l.startswith(">")))
html = f"""<html><head><meta charset="utf-8"><style>{css}</style></head><body>
<div class="str naslov"><h1>OSNOVNA NULA</h1><p>kratka priča i strip u devet slika</p>
<p style="margin-top:10mm">Vizija: Srećko Jovančević · Tekst i crteži: Claude (Anthropic)</p>
<div style="max-width:200mm;margin-top:10mm;font-size:11pt">{uvod}</div></div>
""" + "".join(f'<div class="str"><img src="file://{t}"></div>' for t in table) + f"""
<div class="tekst">{telo_price}</div><div style="page-break-before:always;font-size:10.5pt;line-height:1.45">{ograde}</div></body></html>"""
open(os.path.join(D, "_print.html"), "w", encoding="utf-8").write(html)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page()
        await pg.goto("file://" + os.path.join(D, "_print.html"))
        await pg.wait_for_timeout(800)
        await pg.pdf(path=os.path.join(D, "osnovna-nula.pdf"), format="A4", landscape=True, print_background=True)
        await b.close()
asyncio.run(main())
os.remove(os.path.join(D, "_print.html"))
