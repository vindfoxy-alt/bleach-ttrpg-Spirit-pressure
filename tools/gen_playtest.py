import re, html as H
from content_pt import PT
src = open("/home/claude/bleach-ttrpg-spirit-pressure/handbook.html", encoding="utf-8").read()
css = re.search(r"<style>(.*?)</style>", src, re.S).group(1)
def slug(t): return re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", t).lower()).strip("-")
body = []; nav = []
for b in PT:
    k = b[0]
    if k == "part": body.append(f'<div class="part" style="--k:#B08D2B"><b>{H.escape(b[1])}</b><span>{H.escape(b[2])}</span></div>')
    elif k == "h1": nav.append((slug(b[1]), b[1])); body.append(f'<h1 id="{slug(b[1])}" style="--k:#B08D2B">{b[1]}</h1>')
    elif k == "h2": body.append(f'<h2>{b[1]}</h2>')
    elif k == "h3": body.append(f'<h3 id="{slug(b[1])}">{b[1]}</h3>')
    elif k == "p": body.append(f"<p>{b[1]}</p>")
    elif k == "bullets": body.append("<ul>" + "".join(f"<li>{x}</li>" for x in b[1]) + "</ul>")
    elif k == "feat": body.append(f'<div class="feat"><h4>{b[1]}</h4><p>{b[2]}</p></div>')
    elif k == "callout": body.append(f'<div class="box"><b>{b[1]}</b><p>{b[2]}</p></div>')
    elif k == "table":
        hd = "".join(f"<th>{h}</th>" for h in b[1]); rows = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in b[2])
        body.append(f'<div class="tw"><table><tr>{hd}</tr>{rows}</table></div>')
navh = "".join(f'<a href="#{i}">{H.escape(t)}</a>' for i, t in nav if i != "playtest-classes")
page = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
 '<title>Playtest Classes | Spirit Pressure</title><style>' + css + '</style></head><body>'
 '<header><b>SPIRIT PRESSURE</b><a href="index.html">Home</a><a href="handbook.html">Handbook (web)</a><a href="kido.html">Kid&#333; reference</a><a href="Spirit_Pressure_Playtest_Classes.pdf">PDF version</a></header>'
 '<div class="wrap"><nav class="toc">' + navh + '</nav>' + "\n".join(body) + '</div></body></html>')
open("/home/claude/bleach-ttrpg-spirit-pressure/playtest.html", "w", encoding="utf-8").write(page)
print("ok")
