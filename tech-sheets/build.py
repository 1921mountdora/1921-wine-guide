#!/usr/bin/env python3
"""Builds the phone pages for staff tech sheets from the same JSON the PDF generator uses.
Put <slug>.json, <slug>.pdf and <slug>.jpg (label photo) in this folder, then: python3 build.py"""
import glob, html, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
CSS = """*{box-sizing:border-box}body{margin:0;background:#FAF6EF;color:#2B2320;font:17px/1.5 -apple-system,BlinkMacSystemFont,"Helvetica Neue",Arial,sans-serif;-webkit-text-size-adjust:100%}
header{background:#2B2320;color:#fff;padding:calc(14px + env(safe-area-inset-top)) 18px 18px}header a{color:#fff;font-size:15px;text-decoration:none;display:inline-block;padding:6px 0 10px}
h1{font-size:25px;line-height:1.2;margin:0 0 6px}.sub{color:#E3A650;font-style:italic;font-size:16px}.st{font-size:14px;font-weight:700;margin-top:8px}
main{max-width:680px;margin:0 auto;padding:18px 18px calc(32px + env(safe-area-inset-bottom))}img{display:block;width:150px;margin:0 auto 6px;border:1px solid #D8CFC2}
h2{color:#7A2230;font-size:17px;margin:24px 0 8px;padding-bottom:5px;border-bottom:1px solid #D8CFC2}p{margin:0 0 10px}
dl{margin:0}dt{color:#7A2230;font-size:13px;font-weight:700;margin-top:10px}dd{margin:0}
.sell{background:#F1E8D8;border:1.5px solid #D6A866;border-radius:12px;padding:14px 16px 6px;margin-top:24px}.sell h2{margin:0 0 8px;border:0;padding:0}
.btn,.row{display:block;background:#7A2230;color:#fff;text-align:center;text-decoration:none;font-weight:700;padding:14px;border-radius:10px;margin-top:22px}
.row{background:#fff;color:#2B2320;text-align:left;border:1px solid #D8CFC2;margin-top:10px}.row small{display:block;font-weight:400;color:#6d625b;font-size:15px}.src{color:#6d625b;font-size:13px;margin-top:18px}"""
page = lambda title, head, body: f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex"><title>{html.escape(title)}</title><style>{CSS}</style></head><body><header>{head}</header><main>{body}</main></body></html>"""
rows = []
for f in sorted(glob.glob("*.json")):
    d = json.load(open(f, encoding="utf-8")); s = f[:-5]; e = html.escape
    title = " ".join(d["title"].replace("·", " ").split())
    h = f'<a href="./">‹ All tech sheets</a><h1>{e(title)}</h1><div class="sub">{e(d["subtitle"])}</div><div class="st">{e(d["style"])} · {e(d["abv_size"])}</div>'
    b = f'<img src="{s}.jpg" alt="{e(title)} label"><h2>THE WINE &amp; THE PRODUCER</h2><p>{d["story"]}</p>'
    b += '<div class="sell"><h2>HOW TO SELL IT</h2>' + "".join(f"<p><b>{i}. {a}</b> {t}</p>" for i, (a, t) in enumerate(d["sell"], 1)) + "</div>"
    b += f'<h2>IN THE GLASS</h2><p>{d["glass"]}</p><h2>SERVICE &amp; PAIRING</h2><p>{d["service"]}</p>'
    b += "<h2>VITAL STATS</h2><dl>" + "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in d["stats_left"] + d["stats_right"]) + "</dl>"
    b += f'<a class="btn" href="{s}.pdf" download="{e(title)} Tech Sheet.pdf">Download the PDF</a><p class="src">Sources: {e(d["sources"])}</p>'
    open(s + ".html", "w", encoding="utf-8").write(page(title + " Tech Sheet", h, b))
    rows.append(f'<a class="row" href="{s}.html">{e(title)}<small>{e(d["style"].title())}</small></a>')
open("index.html", "w", encoding="utf-8").write(page("Wine Tech Sheets", '<a href="/">‹ Staff Guides</a><h1>Wine Tech Sheets</h1>', "".join(rows)))
