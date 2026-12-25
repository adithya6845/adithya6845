"""Generate assets/hackathon-achievements.svg for the profile README.

Run: python3 assets/gen_hackathon_svg.py
Edit AWARDS to keep the graphic in sync with client/src/data/portfolio.ts in the Portfolio repo.
"""
from xml.sax.saxutils import escape

AWARDS = [
    (1, "Build Bengaluru 2.0", "Newton School of Technology, Bengaluru", "₹25,000"),
    (1, "Virtuovation 2.0 · AR/VR", "BNM Institute of Technology, Bengaluru", "₹20,000"),
    (1, "Best Use of Gemma 4 · Hacktoberfest", "KrowdKraft, Bengaluru · + Arduino Uno Q", "₹10,000"),
    (1, "GenBLAZE 2026", "AMC Engineering College, Bengaluru", "₹8,000"),
    (2, "Code Spark 2026", "AMC Engineering College, Bengaluru", "₹20,000"),
    (2, "ImpactX 2026 · Agentic AI", "RNSIT, Bengaluru", "₹10,000"),
    (2, "Nasiko Build-A-Thon 2026", "DronaHQ Recognition, Bengaluru", "₹10,000 credits"),
    (2, "HACK ATTACK 2026", "AMC Engineering College, Bengaluru", "₹5,000"),
    (2, "HACKVERSE Hackathon", "AMC Engineering College, Bengaluru", "₹2,000"),
    (2, "Eureka Startup Pitching Ideathon", "AMC Engineering College, Bengaluru", "Goodies"),
    (3, "Build Bengaluru Hackathon 2026", "Microsoft Luxor Office · + ₹10k credits", "₹5,500"),
    (3, "Hacktoberfest Hack Day 2026", "RV University · + Arduino Uno Q", "₹2,000"),
]

PLACE_LABEL = {1: "1ST", 2: "2ND", 3: "3RD"}
# place -> (badge fill, badge stroke, badge text, rank colour)
PLACE_STYLE = {
    1: ("#F5C542", "#FFE58A", "#1A1206", "#F5C542"),
    2: ("#9DB4FF", "#C7D2FE", "#0B1020", "#9DB4FF"),
    3: ("#F59E7B", "#FCD0AE", "#1A0E06", "#F59E7B"),
}

W = 1200
PAD = 24
CARD_W = (W - PAD * 2 - 16) // 2  # two columns
CARD_H = 74
GAP_Y = 12
HEADER_H = 150

rows = (len(AWARDS) + 1) // 2
H = HEADER_H + rows * (CARD_H + GAP_Y) + PAD + 8

MONO = "ui-monospace, 'SFMono-Regular', 'JetBrains Mono', Menlo, Consolas, monospace"
SANS = "Inter, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"

s = []
a = s.append
a(f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Adithya Kumar hackathon wins: 12 podiums, 4 first places, 117500 rupees in prizes">')
a('''<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1200" y2="''' + str(H) + '''" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#050814"/><stop offset="0.55" stop-color="#0C1326"/><stop offset="1" stop-color="#0A0E22"/>
  </linearGradient>
  <linearGradient id="title" x1="0" y1="0" x2="520" y2="0" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#22D3EE"/><stop offset="1" stop-color="#8B5CF6"/>
  </linearGradient>
  <linearGradient id="bar" x1="0" y1="0" x2="1200" y2="0" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#22D3EE"/><stop offset="0.5" stop-color="#5B6CFF"/><stop offset="1" stop-color="#8B5CF6"/>
  </linearGradient>
  <linearGradient id="sweep" x1="0" y1="0" x2="160" y2="0" gradientUnits="userSpaceOnUse">
    <stop offset="0" stop-color="#22D3EE" stop-opacity="0"/>
    <stop offset="0.5" stop-color="#7DD3FC" stop-opacity="0.12"/>
    <stop offset="1" stop-color="#8B5CF6" stop-opacity="0"/>
  </linearGradient>
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <clipPath id="clip"><rect width="1200" height="''' + str(H) + '''" rx="16"/></clipPath>
  <style>
    .sweep { animation: sweep 9s linear infinite; }
    @keyframes sweep { 0% { transform: translateX(-220px); } 100% { transform: translateX(1420px); } }
    .glow { animation: glow 3.2s ease-in-out infinite; }
    @keyframes glow { 0%,100% { opacity: 0.55; } 50% { opacity: 1; } }
    .pulse { animation: pulse 3.6s ease-in-out infinite; }
    @keyframes pulse { 0%,100% { opacity: 1; } 50% { opacity: 0.35; } }
    .g1 { animation-delay: 0s; } .g2 { animation-delay: 0.6s; } .g3 { animation-delay: 1.2s; }
  </style>
</defs>''')

a('<g clip-path="url(#clip)">')
a(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')
a('<g class="sweep"><rect y="0" width="160" height="' + str(H) + '" fill="url(#sweep)"/></g>')
a(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="none" stroke="#8B9CFF" stroke-opacity="0.5"/>')
a(f'<rect x="24" y="0" width="240" height="4" rx="2" fill="url(#bar)"/>')

# Header
a(f'<g font-family="{MONO}">')
a(f'<text x="{PAD}" y="54" font-size="14" letter-spacing="3" fill="#7C8BB8">$ git log --author="adithya" --grep="won"</text>')
a(f'<text x="{PAD}" y="100" font-size="40" font-weight="800" letter-spacing="1" fill="url(#title)" font-family="{SANS}">HACKATHON WINS &amp; HONORS</text>')
a(f'<rect x="{PAD+3}" y="114" width="10" height="10" fill="#38BDF8" class="pulse"/>')
a('</g>')

# Summary chips (right side of header)
chips = [
    ("12", "PODIUMS"),
    ("4", "FIRST PLACES"),
    ("₹1.17L", "PRIZE MONEY"),
]
cx = 742
for val, lab in chips:
    a(f'<rect x="{cx}" y="30" width="140" height="84" rx="12" fill="#FFFFFF" fill-opacity="0.05" stroke="#FFFFFF" stroke-opacity="0.28"/>')
    a(f'<text x="{cx+70}" y="72" text-anchor="middle" font-family="{SANS}" font-size="30" font-weight="800" fill="#E0E7FF">{escape(val)}</text>')
    a(f'<text x="{cx+70}" y="96" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="2" fill="#7DD3FC">{lab}</text>')
    cx += 150
a(f'<text x="{PAD}" y="142" font-family="{SANS}" font-size="15" fill="#9AA6CF">2026 season · national &amp; campus hackathons · AI, AR/VR, healthcare, security &amp; agentic AI tracks</text>')
a(f'<line x1="{PAD}" y1="{HEADER_H-10}" x2="{W-PAD}" y2="{HEADER_H-10}" stroke="#8B9CFF" stroke-opacity="0.5"/>')

# Cards
for i, (place, event, host, prize) in enumerate(AWARDS):
    col = i % 2
    row = i // 2
    x = PAD + col * (CARD_W + 16)
    y = HEADER_H + row * (CARD_H + GAP_Y)
    fill, stroke, txt, rank = PLACE_STYLE[place]
    a(f'<g>')
    a(f'<rect x="{x}" y="{y}" width="{CARD_W}" height="{CARD_H}" rx="12" fill="#FFFFFF" fill-opacity="0.045" stroke="#FFFFFF" stroke-opacity="0.2"/>')
    a(f'<rect x="{x}" y="{y+12}" width="4" height="{CARD_H-24}" rx="2" fill="{rank}"/>')
    # badge
    a(f'<rect x="{x+18}" y="{y+19}" width="58" height="36" rx="8" fill="{fill}" class="glow"/>')
    a(f'<text x="{x+47}" y="{y+43}" text-anchor="middle" font-family="{MONO}" font-size="17" font-weight="800" fill="{txt}">{PLACE_LABEL[place]}</text>')
    # trophy glyph
    a(f'<path d="M{x+92} {y+22} h12 v4 a6 6 0 0 1 -12 0 z M{x+92} {y+25} h-3 a3 3 0 0 0 3 3 M{x+104} {y+25} h3 a3 3 0 0 1 -3 3 M{x+98} {y+31} v3" stroke="{rank}" stroke-width="1.6" fill="none" stroke-linecap="round"/>')
    # texts (shrunk to fit)
    ev = escape(event)
    size = 17 if len(event) <= 36 else 15
    a(f'<text x="{x+110}" y="{y+33}" font-family="{SANS}" font-size="{size}" font-weight="700" fill="#EEF2FF">{ev}</text>')
    a(f'<text x="{x+110}" y="{y+55}" font-family="{SANS}" font-size="12.5" fill="#8E9BC7">{escape(host)}</text>')
    pw = len(prize) * 7.4 + 22
    a(f'<rect x="{x+CARD_W-18-pw}" y="{y+CARD_H/2-12}" width="{pw}" height="24" rx="12" fill="#060A18" fill-opacity="0.8" stroke="{rank}" stroke-opacity="0.7"/>')
    a(f'<text x="{x+CARD_W-18-pw/2}" y="{y+CARD_H/2+4.5}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{rank}">{escape(prize)}</text>')
    a('</g>')

a('</g></svg>')

with open(__file__.rsplit("/", 1)[0] + "/hackathon-achievements.svg", "w") as f:
    f.write("\n".join(s) + "\n")
print("ok", H)
