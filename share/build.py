#!/usr/bin/env python3
"""Builds Studium's share graphics from the map of fields and the example records.

    python3 share/build.py

Writes, under share/:
  img/tree.png, img/tree-deep.png, img/tree-wide.png  the map of fields (blank, Priya lit, Maya lit)
  img/tree-zoom.png                                   one branch zoomed in: field, branch, then your own questions
  img/og.png                                          the 1200×630 link-preview image for the site
  carousel/slide-1.png … slide-9.png                  a 1080×1350 carousel for LinkedIn and Instagram
  carousel/studium-carousel.pdf                       the same carousel as one PDF (LinkedIn document post)

Needs Chrome, Chromium or Edge (the same one `studium.py card --png` uses). Python 3.9+, standard library only.
"""
import importlib.util
import json
import subprocess
import sys
import tempfile
from html import escape as esc
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "share"
_spec = importlib.util.spec_from_file_location("studium", ROOT / "skills/studium/scripts/studium.py")
S = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(S)

ATLAS = json.loads((ROOT / "skills/studium/reference/atlas.json").read_text(encoding="utf-8"))
SHORT = {"arts": "Arts & design", "humanities": "Humanities", "letters": "Languages", "social": "Social sciences",
         "media": "Media", "business": "Business & law", "life": "Life sciences", "earth": "Earth & climate",
         "physical": "Physical sciences", "math": "Maths & stats", "computing": "Computing & AI",
         "engineering": "Engineering", "health": "Health", "education": "Education", "craft": "AI craft"}
SITE = "arthur-econ.github.io/studium"

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600'
         '&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">')
NAVY, INK2, LINE, COBALT, LITE, YELLOW, WHITE, MUTE = "#0b1630", "#1b2a52", "#3d5291", "#4d74ff", "#8fa9ff", "#ffd84d", "#eef2fa", "#9aa8c3"


def learner(name, as_of):
    home = ROOT / "examples" / name
    rec = S.load(home)
    d = S.compute(rec, S.parse_date(as_of), home=home)
    return {k: (v["level"], v["branches"]) for k, v in d["fields"].items() if v["level"] > 0}


def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return tuple(u ** 3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t ** 3 * e for a, b, c, e in zip(p0, p1, p2, p3))


def tree_svg(lit=None, label=30, sprigs="all"):
    """The map as a tree: a trunk, one branch per domain, one leaf per field. Lit leaves grow with their level."""
    lit = lit or {}
    W, H = 1000, 1080
    doms = ATLAS["domains"]
    n = len(doms)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" '
             f'aria-label="The map of fields as a tree: {n} domains, {sum(len(d["fields"]) for d in doms)} fields">',
             f'<path d="M484,{H - 14} L516,{H - 14} L504,40 L496,40 Z" fill="#26386b"/>']
    glows, leaves, labels = [], [], []
    for i, dom in enumerate(doms):
        y = H - 70 - i * 63
        s = -1 if i % 2 == 0 else 1
        p0, p1, p2, p3 = (500, y), (500 + s * 140, y - 4), (500 + s * 320, y - 52), (500 + s * 455, y - 104)
        parts.append(f'<path d="M{p0[0]},{p0[1]} C{p1[0]},{p1[1]} {p2[0]},{p2[1]} {p3[0]},{p3[1]}" fill="none" '
                     f'stroke="#26386b" stroke-width="7" stroke-linecap="round"/>')
        mx, my = bez(p0, p1, p2, p3, 0.5)
        hits = []
        nf = len(dom["fields"])
        for k, f in enumerate(dom["fields"]):
            t = 0.3 + k * (0.66 / max(1, nf - 1))
            x, yy = bez(p0, p1, p2, p3, t)
            key = f"{dom['slug']}/{f}"
            if sprigs == "all" and key not in lit:
                for ang, ln in ((-0.9, 20), (-0.35, 16)):
                    ex, ey = x + s * ln * abs(ang) * 1.4, yy + ln * ang * 1.25
                    glows.append(f'<path d="M{x:.1f},{yy:.1f} L{ex:.1f},{ey:.1f}" stroke="#2c3f75" stroke-width="2" stroke-linecap="round"/>'
                                 f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="3" fill="#2c3f75"/>')
            if key in lit:
                lv, br = lit[key]
                r = 9 + lv * 2.1
                if br and sprigs in ("lit", "all"):
                    d = 1
                    x1, y1 = x + s * (r + 30), yy + d * (r + 22)
                    x2, y2 = x1 + s * 30, y1 + d * 26
                    x3, y3 = x1 + s * 38, y1 - d * 2
                    glows.append(f'<path d="M{x:.1f},{yy:.1f} Q{x + s * (r + 6):.1f},{y1:.1f} {x1:.1f},{y1:.1f}" fill="none" stroke="{YELLOW}" stroke-width="4" stroke-linecap="round"/>'
                                 f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} M{x1:.1f},{y1:.1f} L{x3:.1f},{y3:.1f}" stroke="{YELLOW}" stroke-width="2.5" stroke-linecap="round" opacity=".75"/>'
                                 f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="8" fill="{YELLOW}"/><circle cx="{x2:.1f}" cy="{y2:.1f}" r="4.5" fill="{YELLOW}" opacity=".8"/>'
                                 f'<circle cx="{x3:.1f}" cy="{y3:.1f}" r="4.5" fill="{YELLOW}" opacity=".8"/>')
                glows.append(f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="{r + 12:.1f}" fill="{COBALT}" opacity=".25"/>')
                if br:
                    leaves.append(f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="{r + 6:.1f}" fill="none" stroke="{YELLOW}" stroke-width="4"/>')
                leaves.append(f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="{r:.1f}" fill="{COBALT}"/>')
                hits.append((f.replace("-", " ").capitalize(), lv, br))
            else:
                leaves.append(f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="8" fill="{INK2}" stroke="{LINE}" stroke-width="2"/>')
        name = esc(SHORT[dom["slug"]])
        if hits:
            fname, lv, br = max(hits, key=lambda h: h[1])
            more = f" +{len(hits) - 1}" if len(hits) > 1 else ""
            up = 30 if br else 0
            labels.append(f'<text x="{mx:.0f}" y="{my - 70 - up:.0f}" text-anchor="middle" font-family="IBM Plex Mono, monospace" '
                          f'font-size="{label * 0.66:.0f}" letter-spacing="1.5" fill="{LITE}">{name.upper()}</text>'
                          f'<text x="{mx:.0f}" y="{my - 36 - up:.0f}" text-anchor="middle" font-family="Space Grotesk, sans-serif" '
                          f'font-weight="700" font-size="{label * 1.05:.0f}" fill="#ffffff">{esc(fname)} '
                          f'<tspan fill="{YELLOW}">{S.fmt_level(lv)}</tspan>{more}</text>')
            if br:
                b, bl = max(br.items(), key=lambda kv: kv[1])
                labels.append(f'<text x="{mx:.0f}" y="{my - 38:.0f}" text-anchor="middle" font-family="IBM Plex Sans, sans-serif" '
                              f'font-size="{label * 0.7:.0f}" fill="{YELLOW}">specialty: {esc(b.replace("-", " "))}</text>')
        else:
            labels.append(f'<text x="{mx:.0f}" y="{my - 28:.0f}" text-anchor="middle" font-family="Space Grotesk, sans-serif" '
                          f'font-weight="600" font-size="{label}" fill="{WHITE if not lit else "#6f7ea3"}">{name}</text>')
    parts += glows + leaves
    parts.append(f'<circle cx="500" cy="{H - 14}" r="14" fill="{YELLOW}"/>'
                 f'<text x="526" y="{H - 6}" font-family="IBM Plex Mono, monospace" font-size="22" fill="{YELLOW}">YOU START HERE</text>')
    parts += labels
    parts.append("</svg>")
    return "".join(parts)


def wrap(text, n):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    return lines + [cur]


def zoom_svg(label=30):
    """One branch, zoomed in. A domain forks into fields, a field into branches you name yourself, and a branch into
    your own questions, each answer opening the next. The lit path is Priya's (a simulated test learner)."""
    W, H, X = 1000, 1080, 500
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="One branch zoomed in: Life sciences '
           f'forks into seven fields, Ecology into branches such as network ecology, and network ecology into Priya\'s own research questions">']
    rows = [  # y, kicker, name, level, siblings (label, x)
        (1000, "DOMAIN", "Life sciences", None, []),
        (790, "FIELD", "Ecology", 7.0, [("neuroscience", 90), ("genetics", 200), ("biology", 300),
                                        ("evolution", 705), ("microbiology", 815), ("biochemistry", 920)]),
        (580, "BRANCH · NAME YOUR OWN", "Network ecology", 7.0, [("population", 120), ("community", 270),
                                                                ("behaviour", 800), ("restoration", 880)]),
    ]
    fs, ks = label * 1.15, label * 0.56
    pills, twigs = [], []
    prev = None
    for y, kick, name, lv, sibs in rows:
        if prev is not None:
            twigs.append(f'<path d="M{X},{prev} L{X},{y}" stroke="{COBALT}" stroke-width="9" stroke-linecap="round"/>')
            for j, (sl, sx) in enumerate(sibs):
                up = j % 2 == 0
                sy = y + (-30 if up else 34)
                twigs.append(f'<path d="M{X},{prev - 20} C{X},{prev - 90} {sx},{sy + 90} {sx},{sy}" fill="none" stroke="#26386b" '
                             f'stroke-width="4" stroke-linecap="round"/><circle cx="{sx}" cy="{sy}" r="9" fill="{INK2}" stroke="{LINE}" stroke-width="2"/>'
                             f'<text x="{sx}" y="{sy - 20 if up else sy + 38}" text-anchor="middle" font-family="IBM Plex Sans, sans-serif" '
                             f'font-size="{label * 0.66:.0f}" fill="#7f8db0">{esc(sl)}</text>')
        lvl = f" {S.fmt_level(lv)}" if lv is not None else ""
        w = max(len(kick) * ks * 0.66, (len(name) + len(lvl)) * fs * 0.54) + 52
        pills.append(f'<rect x="{X - w / 2:.0f}" y="{y - 46}" width="{w:.0f}" height="92" rx="8" fill="{NAVY}" stroke="{COBALT}" stroke-width="3"/>'
                     f'<text x="{X}" y="{y - 14}" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="{ks:.0f}" '
                     f'letter-spacing="1.5" fill="{LITE}">{kick}</text>'
                     f'<text x="{X}" y="{y + 28}" text-anchor="middle" font-family="Space Grotesk, sans-serif" font-weight="700" '
                     f'font-size="{fs:.0f}" fill="#ffffff">{esc(name)}<tspan fill="{YELLOW}">{lvl}</tspan></text>')
        prev = y - 46
    out.append(f'<path d="M{X - 10},{H} L{X + 10},{H} L{X + 5},1040 L{X - 5},1040 Z" fill="{COBALT}"/>')
    out += twigs
    # Questions: the branch opens into the learner's own questions, and each answer opens the next.
    qfs = label * 0.92
    cards = [("THE QUESTION SHE DEFENDED", "Are hummingbird–plant networks really less nested?", 60, 262, True),
             ("WHAT IT OPENED NEXT", "What explains the degree distribution of hummingbird networks?", 540, 70, False)]
    boxes = []
    for tag, q, x0, y0, solid in cards:
        lines = wrap(q, 23)
        w, h = 400, 62 + len(lines) * qfs * 1.24
        boxes.append((x0, y0, w, h))
        body = "".join(f'<text x="{x0 + 22}" y="{y0 + 48 + (j + 1) * qfs * 1.2:.0f}" font-family="Space Grotesk, sans-serif" font-weight="600" '
                       f'font-size="{qfs:.0f}" fill="{NAVY if solid else WHITE}">{esc(ln)}</text>' for j, ln in enumerate(lines))
        pills.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h:.0f}" rx="8" fill="{YELLOW if solid else NAVY}" stroke="{YELLOW}" stroke-width="3"/>'
                     f'<text x="{x0 + 22}" y="{y0 + 38}" font-family="IBM Plex Mono, monospace" font-size="{label * 0.54:.0f}" letter-spacing="1.5" '
                     f'fill="{NAVY if solid else YELLOW}">{tag}</text>{body}')
    (ax, ay, aw, ah), (bx, by, bw, bh) = boxes
    out.append(f'<path d="M{X},{prev} C{X},{prev - 70} {ax + aw / 2:.0f},{ay + ah + 80:.0f} {ax + aw / 2:.0f},{ay + ah:.0f}" fill="none" '
               f'stroke="{YELLOW}" stroke-width="5" stroke-linecap="round"/>'
               f'<path d="M{ax + aw - 60:.0f},{ay} C{ax + aw - 60:.0f},{ay - 60} {bx - 10},{by + bh - 40:.0f} {bx},{by + bh - 40:.0f}" fill="none" '
               f'stroke="{YELLOW}" stroke-width="4" stroke-linecap="round" stroke-dasharray="2 11"/>'
               f'<text x="{bx + bw / 2:.0f}" y="{by + bh + 44:.0f}" text-anchor="middle" font-family="IBM Plex Mono, monospace" '
               f'font-size="{label * 0.6:.0f}" letter-spacing="1.5" fill="{YELLOW}">AND THE NEXT, AND THE NEXT…</text>')
    out += pills
    out.append("</svg>")
    return "".join(out)


BASE_CSS = f"""*{{box-sizing:border-box}}html,body{{margin:0}}
body{{background:{NAVY};color:{WHITE};font:30px/1.45 "IBM Plex Sans",system-ui,sans-serif}}
.k{{font:500 22px/1.4 "IBM Plex Mono",monospace;letter-spacing:.1em;text-transform:uppercase;color:{MUTE}}}.k b{{color:{WHITE};font-weight:500}}
h1,h2{{font-family:"Space Grotesk",system-ui,sans-serif;font-weight:700;letter-spacing:-0.035em;margin:0}}
h1{{font-size:104px;line-height:1.1}}h2{{font-size:78px;line-height:1.02}}
.hl{{background:{YELLOW};color:{NAVY};padding:0 .12em;-webkit-box-decoration-break:clone;box-decoration-break:clone}}
p{{margin:0;color:#cdd6e8}}p b{{color:#fff;font-weight:600}}
.mono{{font:500 22px/1.4 "IBM Plex Mono",monospace;letter-spacing:.06em;text-transform:uppercase}}
"""


def slide(body, n, total, cue=False):
    foot = (f'<div class="foot"><span><b>Studium</b> · {SITE}</span><span>{"Swipe →" if cue else f"{n} / {total}"}</span></div>')
    return (f'<section class="slide">{body}{foot}</section>')


SLIDE_CSS = BASE_CSS + f""".slide{{width:1080px;height:1350px;padding:84px 80px 70px;display:flex;flex-direction:column;position:relative;overflow:hidden;page-break-after:always;break-after:page}}
.foot{{margin-top:auto;display:flex;justify-content:space-between;font:500 22px/1 "IBM Plex Mono",monospace;letter-spacing:.06em;text-transform:uppercase;color:{MUTE};padding-top:26px;border-top:1px solid #22325a}}
.foot b{{color:{WHITE};font-weight:500}}
.card{{display:block;width:100%;border-radius:10px;border:1px solid #2c3f73;box-shadow:0 30px 80px rgba(0,0,0,.45)}}
.steps{{display:flex;flex-direction:column;gap:34px;margin-top:56px}}
.st{{display:grid;grid-template-columns:96px 1fr;gap:28px;align-items:start}}
.st i{{font:700 52px/96px "Space Grotesk",sans-serif;font-style:normal;text-align:center;width:96px;height:96px;border-radius:50%;background:{COBALT};color:#fff}}
.st b{{display:block;font:700 48px/1.1 "Space Grotesk",sans-serif;color:#fff;margin:6px 0 8px}}.st p{{font-size:33px;line-height:1.35}}
.loop{{margin-top:44px;padding:24px 28px;border-left:6px solid {YELLOW};background:#13214a;font-size:33px;line-height:1.35}}.loop b{{color:{YELLOW}}}
.tree{{flex:1 1 0;min-height:0;display:flex;align-items:center;justify-content:center;margin:24px -20px 6px}}.tree svg{{height:100%;width:auto;max-width:100%}}
.sub{{font-size:35px;line-height:1.4;margin-top:20px}}.note{{font-size:27px;line-height:1.4;color:{MUTE};margin-top:40px;max-width:30em}}.note b{{color:{WHITE};font-weight:600}}.sim{{font-size:22px;color:{MUTE};margin-top:8px}}
.tx{{margin-top:50px;display:flex;flex-direction:column;gap:0;border-top:1px solid #22325a}}
.ln{{display:grid;grid-template-columns:190px 1fr;gap:24px;padding:28px 0;border-bottom:1px solid #22325a;font-size:36px;line-height:1.35}}
.ln>span{{font:500 22px/1.9 "IBM Plex Mono",monospace;letter-spacing:.08em;color:{MUTE}}}.ln.you>span{{color:{LITE}}}
.ln.feint{{background:linear-gradient(90deg,rgba(255,216,77,.13),transparent)}}.tag{{display:inline-block;margin-top:10px;font:500 20px/1 "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase;background:{YELLOW};color:{NAVY};padding:7px 10px;border-radius:3px}}
.scale{{position:relative;height:16px;border-radius:3px;background:#1a2850;margin:70px 0 20px}}.scale .f{{position:absolute;left:0;top:0;bottom:0;width:70%;background:{COBALT};border-radius:3px}}
.scale em{{position:absolute;top:-52px;transform:translateX(-50%);font:500 20px/1 "IBM Plex Mono",monospace;letter-spacing:.06em;text-transform:uppercase;color:{MUTE};font-style:normal;white-space:nowrap}}
.scale em::after{{content:"";position:absolute;left:50%;top:30px;width:1px;height:38px;background:#3a4c7d}}.scale em.lo{{top:-26px}}.scale em.lo::after{{top:22px;height:20px}}
.chal{{margin-top:50px;padding:34px 36px;background:{YELLOW};color:{NAVY};border-radius:6px}}.chal b{{display:block;font:700 46px/1.1 "Space Grotesk",sans-serif;margin-bottom:10px}}
.url{{font:700 54px/1.1 "Space Grotesk",sans-serif;color:#fff;margin-top:60px;letter-spacing:-0.02em}}
"""


def slides(deep, wide):
    T = 9
    out = []
    card = (ROOT / "examples/priya/card.png").resolve().as_uri()
    out.append(slide(f"""<div class="k"><b>Studium</b> · an open experiment in learning</div>
<h1 style="margin-top:50px;font-size:96px;line-height:1.18">Rethinking university <span class="hl">in the age of AI.</span></h1>
<p class="sub" style="margin-top:40px">An open experiment with no courses and no grades. Learn anything with AI, make something real, defend it in a 15-minute conversation.</p>
<div style="margin-top:auto;margin-bottom:40px"><img class="card" src="{card}" alt=""></div>""", 1, T, cue=True))
    out.append(slide("""<div class="k">How it works</div><h2 style="margin-top:22px">Four steps, on repeat</h2>
<div class="steps">
<div class="st"><i>1</i><div><b>Pick a question</b><p>Anything you're curious about, in any field.</p></div></div>
<div class="st"><i>2</i><div><b>Make something</b><p>Learn with any AI, then build a real thing: an analysis, an app, an essay, a business.</p></div></div>
<div class="st"><i>3</i><div><b>Defend it</b><p>A 15-minute conversation with an AI examiner. A second AI marks it blind.</p></div></div>
<div class="st"><i>4</i><div><b>Grow your diploma</b><p>Each field gets a level from 0 to 10, and the diploma never closes.</p></div></div>
</div>
<div class="loop">Every viva ends with <b>“What question does this open?”</b> That's your next step.</div>""", 2, T))
    out.append(slide(f"""<div class="k">The map</div><h2 style="margin-top:22px">Start anywhere</h2>
<p class="sub">15 domains, 90 fields. Each branch is a domain, each leaf a field you can grow.</p>
<div class="tree">{tree_svg(label=37)}</div>""", 3, T))
    out.append(slide(f"""<div class="k">Your path</div><h2 style="margin-top:22px">Go deep…</h2>
<p class="sub">Priya, an ecologist: master's level in ecology, specialising in network ecology.</p><p class="sim">Example from a simulated test learner</p>
<div class="tree">{tree_svg(deep, label=37)}</div>""", 4, T))
    out.append(slide(f"""<div class="k">Your path</div><h2 style="margin-top:22px">…or go wide</h2>
<p class="sub">Maya, just out of school: five fields started, two works defended.</p><p class="sim">Example from a simulated test learner</p>
<div class="tree">{tree_svg(wide, label=37)}</div>""", 5, T))
    out.append(slide(f"""<div class="k">Zoom into one branch</div><h2 style="margin-top:22px">There's no bottom</h2>
<p class="sub">Each answer opens the next question.</p>
<div class="tree">{zoom_svg(label=34)}</div>""", 6, T))
    out.append(slide("""<div class="k">The viva</div><h2 style="margin-top:22px">Defend it in conversation</h2>
<div class="tx">
<div class="ln"><span>EXAMINER</span><div>Walk me through what you built.</div></div>
<div class="ln"><span>EXAMINER</span><div>Before we run it: what do you predict happens if we double the data?</div></div>
<div class="ln feint"><span>EXAMINER</span><div>And you removed the outliers first, right?<br><span class="tag">a planted false claim</span></div></div>
<div class="ln you"><span>YOU</span><div>No, I didn't. That would hide exactly what I'm looking for.</div></div>
</div>
<p class="sub" style="margin-top:44px">One question at a time. A second AI marks the transcript blind. <b>Passing beats bluffing.</b></p>
<p class="note">AI vivas already work: NYU Stern's Viva has been used with 2,500+ students at 20+ universities. <b>Studium makes it fully AI, open source, and one record across every field.</b></p>""", 7, T))
    out.append(slide(f"""<div class="k">The diploma</div><h2 style="margin-top:22px">It grows with you</h2>
<div style="margin-top:44px"><img class="card" src="{card}" alt=""></div>
<div class="scale"><div class="f"></div><em style="left:20%">school</em><em style="left:60%">bachelor's</em><em class="lo" style="left:70%">master's</em><em style="left:80%">doctorate</em></div>
<p class="sub">Every field on one scale from 0 to 10. Above 7, the world has to agree: users, citations, peer review.</p>
<p class="sub">Plus what you made, how sure each level is, and the questions you're chasing next.</p>""", 8, T))
    out.append(slide(f"""<div class="k">Try it</div><h2 style="margin-top:22px">Free, open,<br>and yours</h2>
<p class="sub" style="margin-top:30px">Runs as a Claude skill, or as one prompt for any AI. Your record is a folder you own.</p>
<div class="chal"><b>The 15-minute challenge</b>Defend one thing you built this month. Post your card.</div>
<div class="url">{SITE}</div>
<p class="sim" style="margin-top:18px;font-size:24px">An open experiment. AI-assessed, not an accredited degree.</p>""", 9, T))
    return out


def page(body, css, w, h, extra=""):
    return (f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{css}'
            f'@page{{size:{w}px {h}px;margin:0}}{extra}</style></head><body>{body}</body></html>')


def shoot(html, png, w, h, scale=1):
    chrome = S.find_chrome()
    if not chrome:
        sys.exit("No Chrome, Chromium or Edge found.")
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "page.html"
        src.write_text(html, encoding="utf-8")
        cmd = [chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={tmp}/p", "--allow-file-access-from-files",
               f"--window-size={w},{h}", f"--force-device-scale-factor={scale}", "--virtual-time-budget=8000"]
        cmd += ([f"--print-to-pdf={png}", "--no-pdf-header-footer"] if str(png).endswith(".pdf") else [f"--screenshot={png}"])
        r = subprocess.run(cmd + [src.as_uri()], capture_output=True, text=True, timeout=120)
    if r.returncode != 0 or not Path(png).exists():
        sys.exit(f"Chrome failed on {png}:\n" + (r.stderr or r.stdout)[-600:])
    png = Path(png)
    print("Wrote", png.relative_to(ROOT) if ROOT in png.parents else png)


def main():
    (OUT / "img").mkdir(exist_ok=True)
    (OUT / "carousel").mkdir(exist_ok=True)
    deep, wide = learner("priya", "2027-07-21"), learner("maya", "2027-01-20")
    tree_css = BASE_CSS + "body{padding:30px}svg{display:block;width:1000px;height:1080px}"
    for name, lit in (("tree", None), ("tree-deep", deep), ("tree-wide", wide)):
        shoot(page(tree_svg(lit), tree_css, 1060, 1140), OUT / "img" / f"{name}.png", 1060, 1140, scale=2)
    shoot(page(zoom_svg(), tree_css, 1060, 1140), OUT / "img" / "tree-zoom.png", 1060, 1140, scale=2)
    og_css = BASE_CSS + f"""body{{width:1200px;height:630px;overflow:hidden;display:grid;grid-template-columns:1fr 470px;gap:20px;padding:56px 50px 50px 64px}}
.l{{display:flex;flex-direction:column}}h1{{font-size:64px;line-height:1.18;margin-top:30px}}.l p{{font-size:27px;margin-top:26px}}.l .mono{{margin-top:auto;color:{MUTE}}}
svg{{width:470px;height:auto;margin-top:-20px}}"""
    og = (f'<div class="l"><div class="k"><b>Studium</b> · an open experiment</div><h1>Rethinking university <span class="hl">in the age of AI.</span></h1>'
          f'<p>No courses, no grades. Learn anything with AI, make something real, and defend it in conversation.</p>'
          f'<div class="mono">{SITE}</div></div><div>{tree_svg(wide, label=34)}</div>')
    shoot(page(og, og_css, 1200, 630), OUT / "img" / "og.png", 1200, 630, scale=2)
    ss = slides(deep, wide)
    for i, s in enumerate(ss, 1):
        shoot(page(s, SLIDE_CSS, 1080, 1350), OUT / "carousel" / f"slide-{i}.png", 1080, 1350)
    shoot(page("".join(ss), SLIDE_CSS, 1080, 1350), OUT / "carousel" / "studium-carousel.pdf", 1080, 1350)


if __name__ == "__main__":
    main()
