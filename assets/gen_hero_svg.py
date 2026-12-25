"""Generate assets/profile-hero.svg: a glassmorphism / neon dev-card hero for the README.

Run: python3 assets/gen_hero_svg.py
"""
import math
import random
from xml.sax.saxutils import escape

W, H = 1200, 675
BG0, BG1 = "#050814", "#0C1326"
CYAN, VIOLET, EMERALD = "#22D3EE", "#8B5CF6", "#34D399"
GOLD, SILVER, BRONZE = "#F5C542", "#9DB4FF", "#F59E7B"
SANS = "Inter, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
MONO = "ui-monospace, 'SFMono-Regular', Menlo, Consolas, monospace"

NAME1, NAME2 = "ADITHYA", "KUMAR"
ROLE = "AI & AR/VR ENGINEER"
PILLS = [
    ["PYTHON", "TYPESCRIPT", "KOTLIN", "REACT"],
    ["FASTAPI", "OPENCV", "TENSORFLOW", "YOLOV8"],
    ["WEBAR", "LLMs & AGENTS", "NODE.JS"],
]
LINKS = [("LINKEDIN", 0.11), ("GITHUB", 0.5), ("PORTFOLIO", 0.89)]
FOOTER2 = ["AMC Engineering College, Bengaluru", "AI & Vision", "AR/VR", "Full-Stack", "Agentic AI"]

rnd = random.Random(7)
s = []
a = s.append

# ---------------------------------------------------------------- globe maths
GC = (292, 340)
GR = 86
fib = []
n = 64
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

# ---------------------------------------------------------------- svg start
a(f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" role="img" aria-label="{NAME1.title()} {NAME2.title()}, AI and AR/VR engineer, 12x hackathon winner">')
a(f'''<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="{W}" y2="{H}" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="{BG0}"/><stop offset="0.55" stop-color="{BG1}"/><stop offset="1" stop-color="#070B1A"/>
  </linearGradient>
  <radialGradient id="glowL" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(250 250) rotate(90) scale(260 300)">
    <stop offset="0" stop-color="{CYAN}" stop-opacity="0.16"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="glowR" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(1010 120) rotate(90) scale(320 420)">
    <stop offset="0" stop-color="{VIOLET}" stop-opacity="0.20"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="globeGlow" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate({GC[0]} {GC[1]}) scale({GR*1.6})">
    <stop offset="0" stop-color="#BFE9FF" stop-opacity="0.22"/><stop offset="0.55" stop-color="{CYAN}" stop-opacity="0.07"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="sphere" cx="0.38" cy="0.35" r="0.75">
    <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.20"/><stop offset="0.6" stop-color="#5EE6FF" stop-opacity="0.10"/><stop offset="1" stop-color="#0B1A33" stop-opacity="0.25"/>
  </radialGradient>
  <radialGradient id="pedGlow" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="#E0FBFF"/><stop offset="0.35" stop-color="{CYAN}" stop-opacity="0.7"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="frame" x1="0" y1="0" x2="{W}" y2="{H}" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="{CYAN}" stop-opacity="0.9"/><stop offset="0.45" stop-color="#5B6CFF" stop-opacity="0.35"/>
    <stop offset="1" stop-color="{VIOLET}" stop-opacity="0.9"/>
  </linearGradient>
  <linearGradient id="glass" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.09"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0.025"/>
  </linearGradient>
  <linearGradient id="glassEdge" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.55"/><stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.12"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0.35"/>
  </linearGradient>
  <linearGradient id="bar" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#FFFFFF" stop-opacity="0.04"/><stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.08"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0.04"/>
  </linearGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#FFE58A"/><stop offset="1" stop-color="#F5A524"/>
  </linearGradient>
  <linearGradient id="pedTop" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#C9F5FF" stop-opacity="0.55"/><stop offset="1" stop-color="#7C8CFF" stop-opacity="0.25"/>
  </linearGradient>
  <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
  <filter id="soft2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2"/></filter>
  <clipPath id="frameClip"><rect x="10" y="10" width="{W-20}" height="{H-20}" rx="26"/></clipPath>
  <clipPath id="avaClip"><circle cx="292" cy="78" r="30"/></clipPath>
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
    @keyframes hi {{ 0%, 12% {{ opacity: 0; }} 3%, 9% {{ opacity: 1; }} 15%, 100% {{ opacity: 0; }} }}
    .hl {{ animation: hi 12s ease-in-out infinite; }}
    @keyframes shine {{ 0% {{ opacity: 0; }} 3% {{ opacity: 1; }} 9% {{ opacity: 1; }} 12%, 100% {{ opacity: 0; }} }}
    .sh {{ animation: shine 12s ease-in-out infinite; }}
    @keyframes float {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-6px); }} }}
    .float {{ transform-box: view-box; animation: float 6s ease-in-out infinite; }}
    @keyframes ped {{ 0%,100% {{ opacity: 0.75; }} 50% {{ opacity: 1; }} }}
    .ped {{ animation: ped 4s ease-in-out infinite; }}
    @keyframes draw {{ 0% {{ stroke-dashoffset: 160; opacity: 0; }} 10% {{ opacity: 1; }} 45% {{ stroke-dashoffset: 0; }} 75% {{ stroke-dashoffset: 0; opacity: 1; }} 90%, 100% {{ stroke-dashoffset: 0; opacity: 0; }} }}
    .trace {{ stroke-dasharray: 160; animation: draw 12s ease-in-out infinite; }}
    @keyframes cell {{ 0%,100% {{ opacity: 0.25; }} 50% {{ opacity: 0.95; }} }}
    .cell {{ animation: cell 4s ease-in-out infinite; }}
    @keyframes goldpulse {{ 0%,100% {{ opacity: 0.35; }} 50% {{ opacity: 0.8; }} }}
    .goldpulse {{ animation: goldpulse 3.4s ease-in-out infinite; }}
  </style>
</defs>''')

a('<g clip-path="url(#frameClip)">')
a(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')
a(f'<rect width="{W}" height="{H}" fill="url(#glowL)"/>')
a(f'<rect width="{W}" height="{H}" fill="url(#glowR)"/>')

# perspective dot floor
dots = []
y = 470
step = 14
while y < H:
    step = 10 + (y - 470) * 0.11
    x = 20 + ((y // step) % 2) * step / 2
    while x < W:
        o = 0.05 + 0.16 * (y - 470) / (H - 470)
        r = 1.1 + 0.9 * (y - 470) / (H - 470)
        dots.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#BFE9FF" opacity="{o:.2f}"/>')
        x += step
    y += step
a('<g>' + ''.join(dots) + '</g>')

# ---------------------------------------------------------------- emerald matrix floor (right)
a('<g transform="matrix(1 0 -0.55 0.32 640 470)">')
cw = 16
for gy in range(8):
    for gx in range(34):
        if rnd.random() < 0.18:
            continue
        op = round(rnd.uniform(0.12, 0.7), 2)
        d = round(rnd.uniform(0, 4), 2)
        col = EMERALD if rnd.random() > 0.3 else CYAN
        a(f'<rect class="cell" style="animation-delay:{d}s" x="{gx*(cw+3)}" y="{gy*(cw+3)}" width="{cw}" height="{cw}" rx="3" fill="{col}" opacity="{op}"/>')
a('</g>')
a(f'<ellipse cx="1000" cy="540" rx="420" ry="90" fill="{EMERALD}" opacity="0.07" filter="url(#soft)"/>')

# ---------------------------------------------------------------- pedestal
cx0 = GC[0]
ped = [(430, 290, 46), (458, 240, 40), (482, 190, 34), (502, 145, 28)]
for (py, pw, ph) in ped:
    hw = pw / 2
    a(f'<path d="M{cx0-hw} {py} l{hw} {ph} l{hw} {-ph} l{-hw} {-ph} z" fill="#FFFFFF" opacity="0.05"/>')
    a(f'<path d="M{cx0-hw} {py} l{hw} {ph} l{hw} {-ph} l{-hw} {-ph} z" fill="url(#pedTop)" opacity="0.55" stroke="#FFFFFF" stroke-opacity="0.35"/>')
    a(f'<path d="M{cx0} {py+ph} l{hw} {-ph} v{ph*0.55} l{-hw} {ph} z" fill="#7FDDF2" opacity="0.10"/>')
    a(f'<path d="M{cx0-hw} {py} l{hw} {ph} v{ph*0.55} l{-hw} {-ph} z" fill="#5E7BFF" opacity="0.10"/>')
a(f'<ellipse class="ped" cx="{cx0}" cy="{514+15}" rx="120" ry="34" fill="url(#pedGlow)" opacity="0.55"/>')
for rr in (150, 205, 265):
    a(f'<ellipse cx="{cx0}" cy="532" rx="{rr}" ry="{rr*0.26}" stroke="#BFE9FF" stroke-opacity="0.18" stroke-width="1"/>')

# ---------------------------------------------------------------- globe
a(f'<ellipse cx="{GC[0]}" cy="{GC[1]}" rx="{GR*1.7}" ry="{GR*1.7}" fill="url(#globeGlow)"/>')
a(f'<circle cx="{GC[0]}" cy="{GC[1]}" r="{GR}" fill="url(#sphere)"/>')
# latitude lines
for k in (-0.72, -0.42, 0.0, 0.42, 0.72):
    a(f'<ellipse cx="{GC[0]}" cy="{GC[1]+k*GR}" rx="{GR*math.sqrt(1-k*k):.1f}" ry="{GR*0.16:.1f}" stroke="#FFFFFF" stroke-opacity="{0.30 if k==0 else 0.16}" stroke-width="0.8"/>')
# animated meridians
for i, rx in enumerate((GR, GR * 0.74, GR * 0.42)):
    delay = -i * 14 / 6
    a(f'<g class="mer" style="transform-origin:{GC[0]}px {GC[1]}px; animation-delay:{delay:.2f}s"><ellipse cx="{GC[0]}" cy="{GC[1]}" rx="{rx:.1f}" ry="{GR}" stroke="#FFFFFF" stroke-opacity="0.35" stroke-width="0.9"/></g>')
# edges + nodes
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
# orbit rings + electrons
rings = [(168, 46, -22, "ring1"), (180, 34, 28, "ring2"), (150, 70, -58, "ring3")]
for rx, ry, rot, cls in rings:
    a(f'<g class="spin {cls}" style="transform-origin:{GC[0]}px {GC[1]}px"><ellipse cx="{GC[0]}" cy="{GC[1]}" rx="{rx}" ry="{ry}" transform="rotate({rot} {GC[0]} {GC[1]})" stroke="#FFFFFF" stroke-opacity="0.38" stroke-width="1.1"/></g>')
orbs = [(168, -22, "orbA", 3.2), (180, 28, "orbB", 2.6), (150, -58, "orbC", 3.6)]
for rx, rot, cls, r in orbs:
    a(f'<g class="spin {cls}" style="transform-origin:{GC[0]}px {GC[1]}px"><circle cx="{GC[0]+rx}" cy="{GC[1]}" r="{r*3}" fill="{CYAN}" opacity="0.18" filter="url(#soft2)" transform="rotate({rot} {GC[0]} {GC[1]})"/><circle cx="{GC[0]+rx}" cy="{GC[1]}" r="{r}" fill="#E0FBFF" transform="rotate({rot} {GC[0]} {GC[1]})"/></g>')
for (x, y, r) in ((150, 200, 3), (430, 230, 4), (450, 360, 2.5), (140, 400, 2), (455, 150, 2), (165, 440, 3), (415, 420, 2)):
    a(f'<circle class="float" style="animation-delay:{rnd.uniform(0,4):.2f}s" cx="{x}" cy="{y}" r="{r}" fill="{CYAN}" opacity="0.55"/>')

# ---------------------------------------------------------------- avatar badge
a('<g class="float">')
a(f'<circle cx="{GC[0]}" cy="78" r="40" fill="{CYAN}" opacity="0.12" filter="url(#soft)"/>')
a(f'<circle cx="{GC[0]}" cy="78" r="34" fill="url(#glass)" stroke="url(#glassEdge)" stroke-width="1.5"/>')
a(f'<image href="avatar.png" xlink:href="avatar.png" x="{GC[0]-30}" y="48" width="60" height="60" clip-path="url(#avaClip)" preserveAspectRatio="xMidYMid slice"/>')
a(f'<circle cx="{GC[0]}" cy="78" r="34" stroke="{CYAN}" stroke-opacity="0.55" stroke-width="1.2" stroke-dasharray="4 6"/>')
a('</g>')

# ---------------------------------------------------------------- right card
CX, CY, CW, CH = 560, 58, 612, 404
a(f'<rect x="{CX}" y="{CY}" width="{CW}" height="{CH}" rx="20" fill="url(#glass)" stroke="url(#glassEdge)" stroke-width="1.4"/>')
a(f'<rect x="{CX}" y="{CY}" width="{CW}" height="{CH}" rx="20" fill="url(#glowR)" opacity="0.6"/>')
# HUD corner brackets
for (bx, by, sx, sy) in ((CX-18, CY-14, 1, 1), (CX+CW+18, CY-14, -1, 1), (CX-18, CY+CH+14, 1, -1), (CX+CW+18, CY+CH+14, -1, -1)):
    a(f'<path d="M{bx} {by+sy*22} V{by} H{bx+sx*22}" stroke="#FFFFFF" stroke-opacity="0.55" stroke-width="2"/>')
# name panel
a(f'<rect x="{CX+22}" y="{CY+22}" width="{CW-44}" height="158" rx="16" fill="url(#glass)" stroke="url(#glassEdge)" stroke-width="1.1"/>')
a(f'<rect x="{CX+22}" y="{CY+22}" width="{CW-44}" height="40" rx="16" fill="#FFFFFF" opacity="0.03"/>')
a(f'<text x="{CX+48}" y="{CY+88}" font-family="{SANS}" font-size="44" font-weight="800" letter-spacing="2.5" fill="#FFFFFF">{NAME1}</text>')
a(f'<text x="{CX+48}" y="{CY+136}" font-family="{SANS}" font-size="44" font-weight="800" letter-spacing="2.5" fill="#FFFFFF">{NAME2}</text>')
a(f'<text x="{CX+50}" y="{CY+166}" font-family="{MONO}" font-size="19" font-weight="700" letter-spacing="3.5" fill="{CYAN}">{escape(ROLE)}<tspan class="cursor" fill="{CYAN}">|</tspan></text>')
# monogram on the right of name panel
a(f'<g opacity="0.9"><rect x="{CX+CW-140}" y="{CY+52}" width="84" height="84" rx="20" fill="#0B1530" stroke="{CYAN}" stroke-opacity="0.6"/><text x="{CX+CW-98}" y="{CY+114}" text-anchor="middle" font-family="{SANS}" font-size="40" font-weight="800" fill="{CYAN}" opacity="0.9">AK</text></g>')

# connector traces behind pills
TR = [
    "M660 300 C 700 318, 720 330, 770 336",
    "M900 280 C 950 268, 990 270, 1030 300",
    "M820 370 C 860 352, 900 352, 930 362",
    "M640 400 C 700 420, 760 420, 820 404",
]
for i, d in enumerate(TR):
    a(f'<path class="trace" style="animation-delay:{i*3:.1f}s" d="{d}" stroke="{CYAN}" stroke-width="1.6" opacity="0.8"/>')

# pills
pill_id = 0
box = {}
for r, row in enumerate(PILLS):
    px = CX + 40
    py = CY + 210 + r * 50
    for label in row:
        tw = len(label) * 8.4 + 34
        tw = max(tw, 92)
        box[label] = (px, py, tw, 32)
        delay = -pill_id * (12 / 11)
        a(f'<rect class="hl" style="animation-delay:{delay:.2f}s" x="{px-3}" y="{py-3}" width="{tw+6}" height="38" rx="19" fill="{CYAN}" opacity="0" filter="url(#soft2)"/>')
        a(f'<rect x="{px}" y="{py}" width="{tw}" height="32" rx="16" fill="#0A1228" fill-opacity="0.75" stroke="#FFFFFF" stroke-opacity="0.28"/>')
        a(f'<rect class="sh" style="animation-delay:{delay:.2f}s" x="{px}" y="{py}" width="{tw}" height="32" rx="16" fill="{CYAN}" opacity="0"/>')
        a(f'<text x="{px+tw/2}" y="{py+21}" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="700" letter-spacing="1.2" fill="#E8EEFF">{escape(label)}</text>')
        px += tw + 16
        pill_id += 1

# award badges (row 4)
ay = CY + 210 + 3 * 50
a(f'<rect x="{CX+40}" y="{ay}" width="300" height="34" rx="17" fill="#1A1608" fill-opacity="0.85" stroke="{GOLD}" stroke-opacity="0.9"/>')
a(f'<rect class="goldpulse" x="{CX+36}" y="{ay-4}" width="308" height="42" rx="21" fill="{GOLD}" opacity="0.3" filter="url(#soft)"/>')
a(f'<text x="{CX+60}" y="{ay+23}" font-family="{MONO}" font-size="14" font-weight="800" letter-spacing="1.4" fill="url(#gold)">&#9733; 12X HACKATHON WINNER</text>')
a(f'<text x="{CX+352}" y="{ay+23}" font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="1.2" fill="{SILVER}">4 FIRST PLACES</text>')
a(f'<rect x="{CX+470}" y="{ay}" width="120" height="34" rx="17" fill="#0A1228" stroke="{GOLD}" stroke-opacity="0.7"/>')
a(f'<text x="{CX+530}" y="{ay+23}" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="800" fill="{GOLD}">&#8377;1.17L</text>')

# ---------------------------------------------------------------- footer bars
BX, BW = 150, W - 300
a(f'<rect x="{BX}" y="492" width="{BW}" height="48" rx="24" fill="url(#bar)" stroke="url(#glassEdge)" stroke-width="1.1"/>')
for lab, fx in LINKS:
    a(f'<text x="{BX+BW*fx}" y="522" text-anchor="middle" font-family="{SANS}" font-size="16" font-weight="700" letter-spacing="2.4" fill="#F4F8FF">{lab}</text>')
a(f'<text x="{BX+BW*0.72}" y="522" text-anchor="middle" font-family="{MONO}" font-size="15" font-weight="700" fill="{CYAN}">@adithya6845</text>')
a(f'<rect x="{BX}" y="552" width="{BW}" height="46" rx="23" fill="url(#bar)" stroke="url(#glassEdge)" stroke-width="1.1"/>')
ft = '  &#183;  '.join(escape(t) for t in FOOTER2)
a(f'<text x="{W/2}" y="581" text-anchor="middle" font-family="{SANS}" font-size="15" fill="#DDE6FF" opacity="0.92">{ft}</text>')

a('</g>')
a(f'<rect x="10" y="10" width="{W-20}" height="{H-20}" rx="26" stroke="url(#frame)" stroke-width="1.6"/>')
a('</svg>')

with open(__file__.rsplit("/", 1)[0] + "/profile-hero.svg", "w") as f:
    f.write("\n".join(s) + "\n")
print("ok")
