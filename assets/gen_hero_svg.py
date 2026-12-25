"""Generate assets/profile-hero.svg: a glassmorphism / neon dev-card hero for the README.

Run: python3 assets/gen_hero_svg.py
Edit the constants below to update the card.
"""
import math
import random
from xml.sax.saxutils import escape

W, H = 1200, 700
BG0, BG1 = "#05070F", "#0A1026"
CYAN, SKY, INDIGO, VIOLET = "#22D3EE", "#38BDF8", "#6366F1", "#8B5CF6"
EMERALD = "#34D399"
GOLD0, GOLD1, GOLD2 = "#FFE08A", "#FFC845", "#FF9F1C"
SANS = "Inter, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, 'SFMono-Regular', Menlo, Consolas, monospace"

NAME1, NAME2 = "ADITHYA", "KUMAR"
ROLE = "AI & AR/VR ENGINEER"
TILES = ["PYTHON", "TYPESCRIPT", "KOTLIN", "REACT"]
PILLS = [["FASTAPI", "OPENCV", "TENSORFLOW", "YOLOV8"], ["WEBAR", "LLMs & AGENTS", "NODE.JS"]]
AWARD = "12X HACKATHON WINNER"
LINKS = [("LINKEDIN", 0.12), ("GITHUB", 0.47), ("PORTFOLIO", 0.88)]
FOOTER2 = ["AMC Engineering College, Bengaluru", "AI & Vision", "AR/VR", "Full-Stack", "Agentic AI"]

# geometry
GC = (292, 372)   # globe centre
GR = 84
CX, CY, CW, CH = 560, 42, 612, 446

rnd = random.Random(7)
s = []
a = s.append

# ---------------------------------------------------------------- globe maths
n = 64
fib = []
for i in range(n):
    z = 1 - 2 * (i + 0.5) / n
    r = math.sqrt(max(0.0, 1 - z * z))
    th = i * 2.399963229728653
    fib.append((r * math.cos(th), r * math.sin(th), z))
edges = []
for i in range(n):
    xi, yi, zi = fib[i]
    for j in range(i + 1, n):
        xj, yj, zj = fib[j]
        d = (xi - xj) ** 2 + (yi - yj) ** 2 + (zi - zj) ** 2
        if d < 0.085:
            edges.append((i, j, (zi + zj) / 2))

a(f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{NAME1.title()} {NAME2.title()}, AI and AR/VR engineer, 12x hackathon winner">')
a(f'''<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="{W}" y2="{H}" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="{BG0}"/><stop offset="0.6" stop-color="{BG1}"/><stop offset="1" stop-color="#070A1A"/>
  </linearGradient>
  <radialGradient id="glowL" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(270 330) rotate(90) scale(300 320)">
    <stop offset="0" stop-color="{CYAN}" stop-opacity="0.20"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="glowR" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(1000 110) rotate(90) scale(360 420)">
    <stop offset="0" stop-color="{SKY}" stop-opacity="0.16"/><stop offset="1" stop-color="{SKY}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="glowV" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(1180 640) scale(420 300)">
    <stop offset="0" stop-color="{INDIGO}" stop-opacity="0.18"/><stop offset="1" stop-color="{INDIGO}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="globeGlow" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate({GC[0]} {GC[1]}) scale({GR*1.9})">
    <stop offset="0" stop-color="#CFF6FF" stop-opacity="0.28"/><stop offset="0.55" stop-color="{CYAN}" stop-opacity="0.08"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="sphere" cx="0.38" cy="0.35" r="0.78">
    <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.22"/><stop offset="0.6" stop-color="#5EE6FF" stop-opacity="0.10"/><stop offset="1" stop-color="#0A1630" stop-opacity="0.3"/>
  </radialGradient>
  <radialGradient id="pedGlow" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="#F0FCFF"/><stop offset="0.35" stop-color="{CYAN}" stop-opacity="0.8"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="frame" x1="0" y1="0" x2="{W}" y2="{H}" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="{CYAN}"/><stop offset="0.5" stop-color="{INDIGO}" stop-opacity="0.45"/><stop offset="1" stop-color="{SKY}"/>
  </linearGradient>
  <linearGradient id="glass" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.085"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0.02"/>
  </linearGradient>
  <linearGradient id="glassEdge" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#E0FAFF" stop-opacity="0.6"/><stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.12"/><stop offset="1" stop-color="#BFD9FF" stop-opacity="0.4"/>
  </linearGradient>
  <linearGradient id="tile" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{INDIGO}"/>
  </linearGradient>
  <linearGradient id="bar" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.03"/><stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.075"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0.03"/>
  </linearGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{GOLD1}"/><stop offset="1" stop-color="{GOLD2}"/>
  </linearGradient>
  <linearGradient id="goldText" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{GOLD0}"/><stop offset="1" stop-color="{GOLD1}"/>
  </linearGradient>
  <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.75"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="pedTop" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#C9F5FF" stop-opacity="0.6"/><stop offset="1" stop-color="#7C8CFF" stop-opacity="0.28"/>
  </linearGradient>
  <linearGradient id="trace" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{CYAN}" stop-opacity="0"/><stop offset="0.5" stop-color="{CYAN}"/><stop offset="1" stop-color="{SKY}" stop-opacity="0"/>
  </linearGradient>
  <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
  <filter id="soft2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2"/></filter>
  <filter id="glowGold" x="-30%" y="-120%" width="160%" height="340%">
    <feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <clipPath id="frameClip"><rect x="10" y="10" width="{W-20}" height="{H-20}" rx="26"/></clipPath>
  <clipPath id="tileClip"><rect x="0" y="0" width="66" height="66" rx="15"/></clipPath>
  <clipPath id="awardClip"><rect x="{CX+40}" y="{CY+396}" width="532" height="42" rx="21"/></clipPath>
  <style>
    .spin {{ transform-box: view-box; }}
    @keyframes r1 {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    @keyframes r2 {{ from {{ transform: rotate(360deg); }} to {{ transform: rotate(0deg); }} }}
    .ring1 {{ animation: r1 26s linear infinite; }} .ring2 {{ animation: r2 34s linear infinite; }} .ring3 {{ animation: r1 19s linear infinite; }}
    @keyframes orb {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    .orbA {{ animation: orb 11s linear infinite; }} .orbB {{ animation: orb 16s linear infinite; }} .orbC {{ animation: orb 22s linear infinite; }}
    @keyframes tw {{ 0%,100% {{ opacity: 0.35; }} 50% {{ opacity: 1; }} }}
    .node {{ animation: tw 3s ease-in-out infinite; }}
    @keyframes merid {{ 0% {{ transform: scaleX(1); }} 25% {{ transform: scaleX(0.02); }} 50% {{ transform: scaleX(-1); }} 75% {{ transform: scaleX(0.02); }} 100% {{ transform: scaleX(1); }} }}
    .mer {{ transform-box: view-box; animation: merid 14s linear infinite; }}
    @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
    .cursor {{ animation: blink 1.05s steps(1, end) infinite; }}
    @keyframes hi {{ 0%, 14% {{ opacity: 0; }} 3%, 10% {{ opacity: 1; }} 16%, 100% {{ opacity: 0; }} }}
    .hl {{ animation: hi 12s ease-in-out infinite; }}
    @keyframes shine {{ 0% {{ opacity: 0; }} 3% {{ opacity: 1; }} 9% {{ opacity: 1; }} 12%, 100% {{ opacity: 0; }} }}
    .sh {{ animation: shine 12s ease-in-out infinite; }}
    @keyframes tilepulse {{ 0%,100% {{ opacity: 0.55; }} 50% {{ opacity: 1; }} }}
    .tileglow {{ animation: tilepulse 3.6s ease-in-out infinite; }}
    @keyframes float {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-6px); }} }}
    .float {{ transform-box: view-box; animation: float 6s ease-in-out infinite; }}
    @keyframes tilefloat {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-4px); }} }}
    .tfloat {{ transform-box: view-box; animation: tilefloat 5s ease-in-out infinite; }}
    @keyframes ped {{ 0%,100% {{ opacity: 0.75; }} 50% {{ opacity: 1; }} }}
    .ped {{ animation: ped 4s ease-in-out infinite; }}
    @keyframes draw {{ 0% {{ stroke-dashoffset: 160; opacity: 0; }} 10% {{ opacity: 1; }} 45% {{ stroke-dashoffset: 0; }} 75% {{ stroke-dashoffset: 0; opacity: 1; }} 90%, 100% {{ stroke-dashoffset: 0; opacity: 0; }} }}
    .trace {{ stroke-dasharray: 160; animation: draw 12s ease-in-out infinite; }}
    @keyframes cell {{ 0%,100% {{ opacity: 0.22; }} 50% {{ opacity: 0.9; }} }}
    .cell {{ animation: cell 4s ease-in-out infinite; }}
    @keyframes goldpulse {{ 0%,100% {{ opacity: 0.45; }} 50% {{ opacity: 0.95; }} }}
    .goldpulse {{ animation: goldpulse 2.8s ease-in-out infinite; }}
    @keyframes sweep {{ 0% {{ transform: translateX(-260px); }} 55% {{ transform: translateX(700px); }} 100% {{ transform: translateX(700px); }} }}
    .gsweep {{ transform-box: view-box; animation: sweep 4.2s ease-in-out infinite; }}
    @keyframes star {{ 0%,100% {{ opacity: 0.6; transform: scale(0.9); }} 50% {{ opacity: 1; transform: scale(1.15); }} }}
    .star {{ transform-box: fill-box; transform-origin: center; animation: star 2.2s ease-in-out infinite; }}
    @keyframes borderflow {{ 0%,100% {{ opacity: 0.7; }} 50% {{ opacity: 1; }} }}
    .bflow {{ animation: borderflow 2.8s ease-in-out infinite; }}
  </style>
</defs>''')

a('<g clip-path="url(#frameClip)">')
a(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')
a(f'<rect width="{W}" height="{H}" fill="url(#glowL)"/>')
a(f'<rect width="{W}" height="{H}" fill="url(#glowR)"/>')
a(f'<rect width="{W}" height="{H}" fill="url(#glowV)"/>')

# perspective dot floor
dots = []
y = 490
while y < H:
    step = 10 + (y - 490) * 0.11
    x = 20 + ((y // step) % 2) * step / 2
    while x < W:
        o = 0.05 + 0.15 * (y - 490) / (H - 490)
        r = 1.1 + 0.9 * (y - 490) / (H - 490)
        dots.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#BFE9FF" opacity="{o:.2f}"/>')
        x += step
    y += step
a('<g>' + ''.join(dots) + '</g>')

# emerald matrix floor
a('<g transform="matrix(1 0 -0.55 0.32 640 490)">')
cw = 16
for gy in range(8):
    for gx in range(34):
        if rnd.random() < 0.2:
            continue
        op = round(rnd.uniform(0.12, 0.7), 2)
        d = round(rnd.uniform(0, 4), 2)
        col = EMERALD if rnd.random() > 0.3 else CYAN
        a(f'<rect class="cell" style="animation-delay:{d}s" x="{gx*(cw+3)}" y="{gy*(cw+3)}" width="{cw}" height="{cw}" rx="3" fill="{col}" opacity="{op}"/>')
a('</g>')
a(f'<ellipse cx="1000" cy="565" rx="420" ry="90" fill="{EMERALD}" opacity="0.07" filter="url(#soft)"/>')

# ---------------------------------------------------------------- pedestal
x0 = GC[0]
for (py, pw, ph) in [(452, 280, 44), (478, 230, 38), (500, 180, 32), (518, 136, 26)]:
    hw = pw / 2
    a(f'<path d="M{x0-hw} {py} l{hw} {ph} l{hw} {-ph} l{-hw} {-ph} z" fill="#FFFFFF" opacity="0.05"/>')
    a(f'<path d="M{x0-hw} {py} l{hw} {ph} l{hw} {-ph} l{-hw} {-ph} z" fill="url(#pedTop)" opacity="0.55" stroke="#FFFFFF" stroke-opacity="0.38"/>')
    a(f'<path d="M{x0} {py+ph} l{hw} {-ph} v{ph*0.55} l{-hw} {ph} z" fill="#7FDDF2" opacity="0.10"/>')
    a(f'<path d="M{x0-hw} {py} l{hw} {ph} v{ph*0.55} l{-hw} {-ph} z" fill="#5E7BFF" opacity="0.10"/>')
a(f'<ellipse class="ped" cx="{x0}" cy="{544}" rx="120" ry="32" fill="url(#pedGlow)" opacity="0.6"/>')
for rr in (150, 205, 265):
    a(f'<ellipse cx="{x0}" cy="558" rx="{rr}" ry="{rr*0.24}" stroke="#BFE9FF" stroke-opacity="0.16" stroke-width="1"/>')

# ---------------------------------------------------------------- globe
a(f'<ellipse cx="{GC[0]}" cy="{GC[1]}" rx="{GR*1.9}" ry="{GR*1.9}" fill="url(#globeGlow)"/>')
a(f'<circle cx="{GC[0]}" cy="{GC[1]}" r="{GR}" fill="url(#sphere)"/>')
for k in (-0.72, -0.42, 0.0, 0.42, 0.72):
    a(f'<ellipse cx="{GC[0]}" cy="{GC[1]+k*GR}" rx="{GR*math.sqrt(1-k*k):.1f}" ry="{GR*0.16:.1f}" stroke="#FFFFFF" stroke-opacity="{0.30 if k==0 else 0.16}" stroke-width="0.8"/>')
for i, rx in enumerate((GR, GR * 0.74, GR * 0.42)):
    a(f'<g class="mer" style="transform-origin:{GC[0]}px {GC[1]}px; animation-delay:{-i * 14 / 6:.2f}s"><ellipse cx="{GC[0]}" cy="{GC[1]}" rx="{rx:.1f}" ry="{GR}" stroke="#FFFFFF" stroke-opacity="0.35" stroke-width="0.9"/></g>')
e = []
for (i, j, z) in edges:
    xi, yi, _ = fib[i]
    xj, yj, _ = fib[j]
    o = 0.22 + 0.45 * (z + 1) / 2
    e.append(f'<line x1="{GC[0]+xi*GR:.1f}" y1="{GC[1]+yi*GR:.1f}" x2="{GC[0]+xj*GR:.1f}" y2="{GC[1]+yj*GR:.1f}" stroke="#E6F7FF" stroke-opacity="{o:.2f}" stroke-width="0.7"/>')
a('<g>' + ''.join(e) + '</g>')
nd = []
for i, (x, y, z) in enumerate(fib):
    o = 0.35 + 0.65 * (z + 1) / 2
    r = 1.2 + 1.4 * (z + 1) / 2
    d = round(rnd.uniform(0, 3), 2)
    nd.append(f'<circle class="node" style="animation-delay:{d}s" cx="{GC[0]+x*GR:.1f}" cy="{GC[1]+y*GR:.1f}" r="{r:.2f}" fill="#FFFFFF" opacity="{o:.2f}"/>')
a('<g>' + ''.join(nd) + '</g>')
for rx, ry, rot, cls in [(165, 45, -22, "ring1"), (176, 33, 28, "ring2"), (148, 68, -58, "ring3")]:
    a(f'<g class="spin {cls}" style="transform-origin:{GC[0]}px {GC[1]}px"><ellipse cx="{GC[0]}" cy="{GC[1]}" rx="{rx}" ry="{ry}" transform="rotate({rot} {GC[0]} {GC[1]})" stroke="#FFFFFF" stroke-opacity="0.4" stroke-width="1.1"/></g>')
for rx, rot, cls, r in [(165, -22, "orbA", 3.2), (176, 28, "orbB", 2.6), (148, -58, "orbC", 3.6)]:
    a(f'<g class="spin {cls}" style="transform-origin:{GC[0]}px {GC[1]}px"><circle cx="{GC[0]+rx}" cy="{GC[1]}" r="{r*3}" fill="{CYAN}" opacity="0.2" filter="url(#soft2)" transform="rotate({rot} {GC[0]} {GC[1]})"/><circle cx="{GC[0]+rx}" cy="{GC[1]}" r="{r}" fill="#E0FBFF" transform="rotate({rot} {GC[0]} {GC[1]})"/></g>')
for (x, y, r) in ((150, 230, 3), (430, 260, 4), (450, 390, 2.5), (140, 430, 2), (455, 180, 2), (170, 470, 3), (415, 450, 2)):
    a(f'<circle class="float" style="animation-delay:{rnd.uniform(0,4):.2f}s" cx="{x}" cy="{y}" r="{r}" fill="{CYAN}" opacity="0.55"/>')

# avatar badge
a('<g class="float">')
a(f'<circle cx="{x0}" cy="84" r="40" fill="{CYAN}" opacity="0.14" filter="url(#soft)"/>')
a(f'<circle cx="{x0}" cy="84" r="34" fill="url(#glass)" stroke="url(#glassEdge)" stroke-width="1.5"/>')
a(f'<circle cx="{x0}" cy="74" r="11" fill="#FFFFFF" opacity="0.95"/><path d="M{x0-19} 104 a19 17 0 0 1 38 0 z" fill="#FFFFFF" opacity="0.95"/>')
a(f'<circle cx="{x0}" cy="84" r="34" stroke="{CYAN}" stroke-opacity="0.6" stroke-width="1.2" stroke-dasharray="4 6"/>')
a('</g>')

# ---------------------------------------------------------------- right card
a(f'<rect x="{CX}" y="{CY}" width="{CW}" height="{CH}" rx="22" fill="url(#glass)" stroke="url(#glassEdge)" stroke-width="1.4"/>')
a(f'<rect x="{CX}" y="{CY}" width="{CW}" height="{CH}" rx="22" fill="url(#glowR)" opacity="0.7"/>')
for (bx, by, sx, sy) in ((CX-18, CY-14, 1, 1), (CX+CW+18, CY-14, -1, 1), (CX-18, CY+CH+14, 1, -1), (CX+CW+18, CY+CH+14, -1, -1)):
    a(f'<path d="M{bx} {by+sy*22} V{by} H{bx+sx*22}" stroke="#FFFFFF" stroke-opacity="0.6" stroke-width="2"/>')
# name panel
a(f'<rect x="{CX+22}" y="{CY+22}" width="{CW-44}" height="156" rx="16" fill="url(#glass)" stroke="url(#glassEdge)" stroke-width="1.1"/>')
a(f'<text x="{CX+48}" y="{CY+86}" font-family="{SANS}" font-size="44" font-weight="800" letter-spacing="2.5" fill="#FFFFFF">{NAME1}</text>')
a(f'<text x="{CX+48}" y="{CY+134}" font-family="{SANS}" font-size="44" font-weight="800" letter-spacing="2.5" fill="#FFFFFF">{NAME2}</text>')
a(f'<text x="{CX+50}" y="{CY+164}" font-family="{MONO}" font-size="19" font-weight="700" letter-spacing="3.5" fill="{CYAN}">{escape(ROLE)}<tspan class="cursor">|</tspan></text>')
a(f'<g><rect x="{CX+CW-138}" y="{CY+50}" width="82" height="82" rx="20" fill="#0B1530" stroke="{CYAN}" stroke-opacity="0.65"/><text x="{CX+CW-97}" y="{CY+111}" text-anchor="middle" font-family="{SANS}" font-size="38" font-weight="800" fill="{CYAN}">AK</text></g>')

# ---------------------------------------------------------------- square tiles (row 1)
TS, TG, TY = 78, 18, CY + 196
TX0 = CX + 40 + (532 - (4 * TS + 3 * TG)) / 2
for i, label in enumerate(TILES):
    tx = TX0 + i * (TS + TG)
    d = -i * 0.9
    a(f'<g class="tfloat" style="transform-box:fill-box; animation-delay:{d}s">')
    a(f'<rect class="tileglow" style="animation-delay:{d}s" x="{tx-4}" y="{TY-4}" width="{TS+8}" height="{TS+8}" rx="19" fill="{CYAN}" opacity="0.5" filter="url(#soft)"/>')
    a(f'<rect class="bflow" style="animation-delay:{d}s" x="{tx}" y="{TY}" width="{TS}" height="{TS}" rx="15" fill="url(#tile)" fill-opacity="0.16"/>')
    a(f'<rect x="{tx}" y="{TY}" width="{TS}" height="{TS}" rx="15" fill="#071026" fill-opacity="0.55" stroke="url(#tile)" stroke-width="1.8"/>')
    a(f'<rect x="{tx+1.5}" y="{TY+1.5}" width="{TS-3}" height="{TS/2.4}" rx="13" fill="#FFFFFF" opacity="0.07"/>')
    a(f'<text x="{tx+TS/2}" y="{TY+TS/2+5}" text-anchor="middle" font-family="{MONO}" font-size="{12 if len(label) <= 6 else 10.5}" font-weight="800" letter-spacing="0.8" fill="#FFFFFF">{label}</text>')
    a('</g>')

# traces behind rows 2-3
for i, dd in enumerate(["M640 330 C 700 348, 760 350, 820 352", "M900 318 C 960 320, 1000 322, 1060 340", "M700 380 C 760 364, 820 366, 880 378"]):
    a(f'<path class="trace" style="animation-delay:{i*3:.1f}s" d="{dd}" stroke="url(#trace)" stroke-width="1.6"/>')

# pills rows 2-3
pid = 0
for r, row in enumerate(PILLS):
    px = CX + 40
    py = CY + 284 + r * 46
    for label in row:
        tw = max(len(label) * 8.4 + 34, 92)
        delay = -pid * 0.9
        a(f'<rect class="hl" style="animation-delay:{delay:.2f}s" x="{px-3}" y="{py-3}" width="{tw+6}" height="38" rx="19" fill="{CYAN}" opacity="0" filter="url(#soft2)"/>')
        a(f'<rect x="{px}" y="{py}" width="{tw}" height="32" rx="16" fill="#071026" fill-opacity="0.7" stroke="#FFFFFF" stroke-opacity="0.3"/>')
        a(f'<rect class="sh" style="animation-delay:{delay:.2f}s" x="{px}" y="{py}" width="{tw}" height="32" rx="16" fill="{CYAN}" opacity="0"/>')
        a(f'<text x="{px+tw/2}" y="{py+21}" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="700" letter-spacing="1.2" fill="#E8EEFF">{escape(label)}</text>')
        px += tw + 16
        pid += 1

# ---------------------------------------------------------------- award badge (big, animated gold)
AY, AX, AW_, AH = CY + 396, CX + 40, 532, 42
a(f'<rect class="goldpulse" x="{AX-8}" y="{AY-8}" width="{AW_+16}" height="{AH+16}" rx="29" fill="{GOLD1}" opacity="0.45" filter="url(#soft)"/>')
a(f'<g filter="url(#glowGold)"><rect x="{AX}" y="{AY}" width="{AW_}" height="{AH}" rx="21" fill="url(#gold)"/></g>')
a(f'<g clip-path="url(#awardClip)"><rect class="gsweep" x="{AX-60}" y="{AY}" width="70" height="{AH}" fill="url(#shine)"/></g>')
a(f'<rect x="{AX+1}" y="{AY+1}" width="{AW_-2}" height="{AH-2}" rx="20" fill="none" stroke="#FFF6D6" stroke-opacity="0.6"/>')
sx = AX + 34
a(f'<path class="star" d="M{sx} {AY+12} l3.2 6.6 7.2 1 -5.2 5.1 1.2 7.2 -6.4 -3.4 -6.4 3.4 1.2 -7.2 -5.2 -5.1 7.2 -1 z" fill="#3A2406"/>')
a(f'<text x="{AX+AW_/2+16}" y="{AY+28}" text-anchor="middle" font-family="{MONO}" font-size="19" font-weight="900" letter-spacing="3" fill="#2A1A03">{AWARD}</text>')

# ---------------------------------------------------------------- footer bars
BX, BW = 150, W - 300
a(f'<rect x="{BX}" y="516" width="{BW}" height="48" rx="24" fill="url(#bar)" stroke="url(#glassEdge)" stroke-width="1.1"/>')
for lab, fx in LINKS:
    a(f'<text x="{BX+BW*fx}" y="546" text-anchor="middle" font-family="{SANS}" font-size="16" font-weight="700" letter-spacing="2.4" fill="#F4F8FF">{lab}</text>')
a(f'<text x="{BX+BW*0.7}" y="546" text-anchor="middle" font-family="{MONO}" font-size="15" font-weight="700" fill="{CYAN}">@adithya6845</text>')
a(f'<rect x="{BX}" y="576" width="{BW}" height="46" rx="23" fill="url(#bar)" stroke="url(#glassEdge)" stroke-width="1.1"/>')
a(f'<text x="{W/2}" y="605" text-anchor="middle" font-family="{SANS}" font-size="15" fill="#DDE6FF" opacity="0.92">{"  &#183;  ".join(escape(t) for t in FOOTER2)}</text>')

a('</g>')
a(f'<rect x="10" y="10" width="{W-20}" height="{H-20}" rx="26" stroke="url(#frame)" stroke-width="1.6"/>')
a('</svg>')

with open(__file__.rsplit("/", 1)[0] + "/profile-hero.svg", "w") as f:
    f.write("\n".join(s) + "\n")
print("ok")
