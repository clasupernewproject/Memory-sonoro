# Genera lo sfondo del livello Natale (artwork/natale.png, 1024x1536) nello stile degli altri livelli.
# Scrive una pagina HTML con l'SVG; poi va fotografata con Chromium a 1024x1536 (Playwright).
# Servono: icon.png (arcobaleno del dorso carte) e ear.png (orecchio), ritagliati dallo sfondo del Mare,
# e i font Fredoka e Nunito (Google Fonts, licenza OFL).
# Le misure della griglia devono restare uguali a .screen.l9 in levels.css.
import random, math
random.seed(9)
W, H = 1024, 1536

# Grid geometry (must match levels.css .screen.l9)
GL, GT, GW, GH = 0.165, 0.334, 0.670, 0.476
gx, gy, gw, gh = GL*W, GT*H, GW*W, GH*H
cg, rg = 0.014*gw, 0.011*gh
cw, ch = (gw-3*cg)/4, (gh-2*rg)/3

s = []
a = s.append

a(f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
 <stop offset="0" stop-color="#0a1850"/><stop offset=".4" stop-color="#16307e"/><stop offset=".72" stop-color="#2e5aa8"/><stop offset="1" stop-color="#6d97d0"/></linearGradient>
<radialGradient id="moonglow"><stop offset="0" stop-color="#fff6c8" stop-opacity=".55"/><stop offset="1" stop-color="#fff6c8" stop-opacity="0"/></radialGradient>
<radialGradient id="moon" cx=".4" cy=".4"><stop offset="0" stop-color="#fffbe2"/><stop offset=".7" stop-color="#ffe9a6"/><stop offset="1" stop-color="#f3cf72"/></radialGradient>
<radialGradient id="winglow"><stop offset="0" stop-color="#ffd76a" stop-opacity=".8"/><stop offset="1" stop-color="#ffb02e" stop-opacity="0"/></radialGradient>
<radialGradient id="bulbglow"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".35" stop-color="#fff" stop-opacity=".35"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<linearGradient id="snow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#cfe2f6"/></linearGradient>
<linearGradient id="snow2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9f3ff"/><stop offset="1" stop-color="#a9c6ea"/></linearGradient>
<linearGradient id="hill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#dbe9fb"/><stop offset="1" stop-color="#8fb0de"/></linearGradient>
<linearGradient id="ribbon" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e5393b"/><stop offset="1" stop-color="#a8141b"/></linearGradient>
<linearGradient id="ribbonDark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a5141a"/><stop offset="1" stop-color="#6e0b10"/></linearGradient>
<linearGradient id="pill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c9a4e"/><stop offset="1" stop-color="#16713a"/></linearGradient>
<linearGradient id="tree1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2fa457"/><stop offset="1" stop-color="#11623a"/></linearGradient>
<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9714a"/><stop offset="1" stop-color="#7d432a"/></linearGradient>
<linearGradient id="wall2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5b6fa8"/><stop offset="1" stop-color="#36457a"/></linearGradient>
<linearGradient id="roof" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a8282c"/><stop offset="1" stop-color="#6b1418"/></linearGradient>
<filter id="sh" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#06102e" flood-opacity=".45"/></filter>
<filter id="shs" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#06102e" flood-opacity=".4"/></filter>
<filter id="blur4"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="blur1"><feGaussianBlur stdDeviation="1.2"/></filter>
<filter id="tsh" x="-10%" y="-30%" width="120%" height="170%"><feDropShadow dx="0" dy="7" stdDeviation="5" flood-color="#030a2a" flood-opacity=".55"/></filter>
<clipPath id="cardclip"><rect x="0" y="0" width="{cw:.1f}" height="{ch:.1f}" rx="16"/></clipPath>
<symbol id="star4" viewBox="-10 -10 20 20"><path d="M0-10 C1 -2 2 -1 10 0 C2 1 1 2 0 10 C-1 2 -2 1 -10 0 C-2 -1 -1 -2 0-10Z" fill="#fff4c4"/></symbol>
<symbol id="flake" viewBox="-12 -12 24 24"><g stroke="#fff" stroke-width="2" stroke-linecap="round" fill="none"><path d="M0-10V10M-8.7-5 8.7 5M-8.7 5 8.7-5"/><path d="M-3-7 0-4 3-7M-3 7 0 4 3 7M-7.6-1 -4.3-1.9 -4.6-5.3M7.6 1 4.3 1.9 4.6 5.3M-7.6 1-4.3 1.9-4.6 5.3M7.6-1 4.3-1.9 4.6-5.3"/></g></symbol>
</defs>
<rect width="{W}" height="{H}" fill="url(#sky)"/>
''')

# aurora-like soft band
a('<path d="M-50 470 C200 380 420 520 640 430 S960 360 1100 420 L1100 520 C900 470 760 560 560 540 S180 520 -50 580Z" fill="#6fe0c4" opacity=".10" filter="url(#blur4)"/>')

# tiny stars
for _ in range(140):
    x, y = random.uniform(0, W), random.uniform(0, 720)
    r = random.choice([1, 1.2, 1.5, 2])
    a(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff" opacity="{random.uniform(.4,.95):.2f}"/>')
# sparkle stars (avoid title zone a bit)
for (x, y, sz) in [(40,40,26),(230,30,20),(560,24,18),(830,30,22),(990,190,26),(70,215,22),(880,140,16),(140,400,18),(905,465,20),(30,470,16),(990,330,18),(255,215,14),(790,212,14)]:
    a(f'<use href="#star4" x="{x-sz/2}" y="{y-sz/2}" width="{sz}" height="{sz}"/>')

# moon with glow (left, like La notte)
a('<circle cx="140" cy="300" r="130" fill="url(#moonglow)"/>')
a('<circle cx="140" cy="300" r="62" fill="url(#moon)"/>')
a('<g fill="#e8c766" opacity=".45"><circle cx="122" cy="285" r="10"/><circle cx="158" cy="322" r="7"/><circle cx="160" cy="280" r="5"/><circle cx="118" cy="325" r="4"/></g>')

# Santa's sleigh flying across the sky (right of the counters)
a('''<g transform="translate(830 245)" filter="url(#shs)">
 <path d="M-40 18 C-10 30 40 28 80 14" stroke="#ffe9a8" stroke-width="2" stroke-dasharray="2 7" fill="none" opacity=".8"/>
 <text x="70" y="10" font-size="44" font-family="Noto Color Emoji" transform="scale(-1 1) translate(-140 0)">🦌</text>
 <text x="100" y="14" font-size="54" font-family="Noto Color Emoji" transform="scale(-1 1) translate(-268 0)">🛷</text>
 <text x="128" y="-8" font-size="34" font-family="Noto Color Emoji">🎅</text>
</g>''')

# distant snowy hills
a('<path d="M0 600 C120 540 230 560 330 600 S560 560 700 590 S900 540 1024 570 V1536H0Z" fill="#9fbbe4" opacity=".7"/>')
a('<path d="M0 680 C150 620 260 650 400 690 S700 640 820 660 S960 630 1024 650 V1536H0Z" fill="url(#hill)"/>')

# pine silhouettes on hills
def pine(x, y, h, col="#1d4c78", snowcap=True):
    w = h*0.55
    p = f'<g transform="translate({x} {y})">'
    for i, f in enumerate([0, .3, .58]):
        ww = w*(0.55+0.45*(i/2))
        top = -h + f*h
        p += f'<path d="M0 {top:.0f} L{ww/2:.0f} {top+h*.45:.0f} L{-ww/2:.0f} {top+h*.45:.0f}Z" fill="{col}"/>'
        if snowcap:
            p += f'<path d="M0 {top:.0f} L{ww*.22:.0f} {top+h*.2:.0f} Q0 {top+h*.15:.0f} {-ww*.22:.0f} {top+h*.2:.0f}Z" fill="#eef5ff"/>'
    p += f'<rect x="{-w*.06:.0f}" y="{-h*.0+0:.0f}" width="{w*.12:.0f}" height="{h*.1:.0f}" fill="#3a2a2a"/></g>'
    return p
for (x, y, h) in [(20,690,110),(75,700,80),(960,690,120),(1010,700,90),(900,700,70)]:
    a(pine(x, y, h, "#24527e"))

# ---------- LEFT VILLAGE ----------
def house(x, y, w, h, wall="url(#wall)", lights=True):
    p = f'<g transform="translate({x} {y})">'
    p += f'<rect x="0" y="0" width="{w}" height="{h}" fill="{wall}" stroke="#3b1f16" stroke-width="3"/>'
    # roof
    p += f'<path d="M-14 4 L{w/2} {-w*.55:.0f} L{w+14} 4Z" fill="url(#roof)" stroke="#3b1013" stroke-width="3"/>'
    # snow on roof
    p += f'<path d="M-18 6 L{w/2} {-w*.55-8:.0f} L{w+18} 6 Q{w+8} 16 {w-4} 8 Q{w*.7:.0f} 18 {w*.55:.0f} 9 Q{w*.35:.0f} 20 {w*.2:.0f} 9 Q2 18 -18 6Z" fill="url(#snow)"/>'
    # chimney
    p += f'<rect x="{w*.68:.0f}" y="{-w*.42:.0f}" width="{w*.14:.0f}" height="{w*.25:.0f}" fill="#8c3b2a" stroke="#3b1f16" stroke-width="2"/>'
    p += f'<rect x="{w*.66:.0f}" y="{-w*.45:.0f}" width="{w*.18:.0f}" height="8" rx="4" fill="#fff"/>'
    # windows
    rows = max(1, int(h // 70))
    for r in range(rows):
        for c in (0.18, 0.58):
            wx, wy = w*c, 18 + r*70
            p += f'<circle cx="{wx+w*.12:.0f}" cy="{wy+20}" r="38" fill="url(#winglow)" opacity=".6"/>'
            p += f'<rect x="{wx:.0f}" y="{wy}" width="{w*.24:.0f}" height="38" rx="4" fill="#ffd668" stroke="#3b1f16" stroke-width="3"/>'
            p += f'<path d="M{wx+w*.12:.0f} {wy} v38 M{wx:.0f} {wy+19} h{w*.24:.0f}" stroke="#3b1f16" stroke-width="2.5"/>'
            p += f'<rect x="{wx-3:.0f}" y="{wy+36}" width="{w*.24+6:.0f}" height="7" rx="3" fill="#fff"/>'
    p += '</g>'
    return p

a(house(-30, 780, 170, 210, "url(#wall)"))
a(house(30, 1000, 150, 200, "url(#wall2)"))
a(house(-40, 1120, 130, 160, "url(#wall)"))

# ---------- RIGHT: BIG CHRISTMAS TREE ----------
def tree(cx, base, h):
    p = f'<g transform="translate({cx} {base})" filter="url(#sh)">'
    p += f'<rect x="-14" y="-10" width="28" height="44" fill="#6b3b22"/>'
    layers = [(1.0, 0), (0.82, .26), (0.62, .5), (0.42, .72)]
    for wf, off in layers:
        ww = h*0.62*wf
        top = -h*(off+0.32)
        bot = -h*off
        p += f'<path d="M0 {top:.0f} L{ww/2:.0f} {bot:.0f} Q0 {bot+14:.0f} {-ww/2:.0f} {bot:.0f}Z" fill="url(#tree1)" stroke="#0b4a28" stroke-width="3"/>'
        p += f'<path d="M{-ww/2+6:.0f} {bot-2:.0f} Q0 {bot+12:.0f} {ww/2-6:.0f} {bot-2:.0f} Q{ww*.3:.0f} {bot-14:.0f} 0 {bot-8:.0f} Q{-ww*.3:.0f} {bot-14:.0f} {-ww/2+6:.0f} {bot-2:.0f}Z" fill="#f4f9ff" opacity=".9"/>'
    # garland lights
    cols = ["#ff4b4b", "#ffd23f", "#4bc2ff", "#ff8be0", "#7dff7a"]
    k = 0
    for i, f in enumerate([.18, .4, .62, .82]):
        y = -h*f
        ww = h*0.62*(1-f*0.75)*0.8
        for j in range(7):
            t = j/6
            x = -ww/2 + t*ww
            yy = y + 10*math.sin(t*math.pi) + (t-.5)*14
            c = cols[k % 5]; k += 1
            p += f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="13" fill="url(#bulbglow)"/><circle cx="{x:.0f}" cy="{yy:.0f}" r="5.5" fill="{c}" stroke="#fff" stroke-width="1.5"/>'
    # baubles
    for (x, y, c) in [(-55,-60,"#e3262e"),(45,-95,"#f2c230"),(-20,-150,"#2f7be0"),(40,-205,"#e3262e"),(-35,-250,"#f2c230"),(10,-300,"#e3262e"),(60,-40,"#2f7be0")]:
        p += f'<circle cx="{x}" cy="{y}" r="11" fill="{c}" stroke="#7a1a10" stroke-width="1.5"/><circle cx="{x-3}" cy="{y-4}" r="3.5" fill="#fff" opacity=".7"/>'
    # star
    p += f'<g transform="translate(0 {-h*1.07:.0f})"><circle r="40" fill="url(#moonglow)"/><path d="M0-30 L8-10 30-9 13 4 19 26 0 14 -19 26 -13 4 -30-9 -8-10Z" fill="#ffd43b" stroke="#c98a00" stroke-width="3" stroke-linejoin="round"/></g>'
    p += '</g>'
    return p

a(tree(945, 900, 400))
# gifts under tree drawn as emoji
a('<g font-family="Noto Color Emoji" filter="url(#shs)"><text x="860" y="955" font-size="62">🎁</text><text x="940" y="965" font-size="72">🎁</text></g>')

# snow ground
a('<path d="M0 1215 C120 1180 260 1210 400 1225 S700 1195 860 1210 S980 1190 1024 1200 V1536H0Z" fill="url(#snow2)"/>')
a('<path d="M0 1290 C160 1250 300 1285 520 1300 S860 1260 1024 1280 V1536H0Z" fill="url(#snow)"/>')
# sparkles on snow
for _ in range(40):
    x, y = random.uniform(0, W), random.uniform(1300, 1530)
    a(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(1,2.4):.1f}" fill="#bcd6f5"/>')

# characters (emoji, cartoon style)
a('<g font-family="Noto Color Emoji" filter="url(#sh)">')
a('<text x="8" y="1470" font-size="190">⛄</text>')               # snowman bottom-left
a('<text x="858" y="1210" font-size="150">🎅</text>')             # Santa bottom-right next to cards
a('<text x="830" y="1500" font-size="120">🎁</text>')             # gifts bottom right
a('<text x="930" y="1515" font-size="80">🎄</text>')
a('<text x="0" y="0" font-size="128" transform="translate(150 665) scale(-1 1)">🦌</text>')  # reindeer on left (mirrored -> looks right)
a('<text x="180" y="1530" font-size="56">🍪</text>')
a('<text x="232" y="1530" font-size="50">🥛</text>')
a('</g>')

# string of lights between counters and cards
def lights(y0, sag):
    p = f'<path d="M-10 {y0} Q512 {y0+sag*2} 1034 {y0}" stroke="#123020" stroke-width="3" fill="none"/>'
    cols = ["#ff4b4b", "#ffd23f", "#4bc2ff", "#7dff7a", "#ff8be0"]
    n = 17
    for i in range(n):
        t = (i+.5)/n
        x = -10 + t*1044
        y = (1-t)**2*y0 + 2*(1-t)*t*(y0+sag*2) + t*t*y0
        c = cols[i % 5]
        p += f'<circle cx="{x:.0f}" cy="{y+12:.0f}" r="20" fill="url(#bulbglow)" opacity=".8"/>'
        p += f'<rect x="{x-4:.0f}" y="{y-2:.0f}" width="8" height="7" fill="#2b3b2b"/>'
        p += f'<ellipse cx="{x:.0f}" cy="{y+12:.0f}" rx="6.5" ry="9.5" fill="{c}" stroke="#ffffffaa" stroke-width="1.5"/>'
    return p
a(lights(458, 22))

# ---------- CARDS (painted backs, like other levels) ----------
for r in range(3):
    for c in range(4):
        x = gx + c*(cw+cg)
        y = gy + r*(ch+rg)
        a(f'<g transform="translate({x:.1f} {y:.1f})" filter="url(#shs)">')
        a(f'<rect x="0" y="0" width="{cw:.1f}" height="{ch:.1f}" rx="16" fill="#d9eef8"/>')
        a(f'<g clip-path="url(#cardclip)"><rect width="{cw:.1f}" height="{ch:.1f}" fill="#d6edf6"/>'
          f'<use href="#flake" x="{cw-40:.0f}" y="10" width="30" height="30" opacity=".55"/>'
          f'<use href="#flake" x="10" y="{ch-40:.0f}" width="30" height="30" opacity=".55"/>'
          f'<use href="#flake" x="{cw-30:.0f}" y="{ch-60:.0f}" width="16" height="16" opacity=".45"/>'
          f'<use href="#flake" x="16" y="18" width="16" height="16" opacity=".45"/></g>')
        isz = cw*0.68
        a(f'<image href="icon.png" x="{(cw-isz)/2:.1f}" y="{(ch-isz)/2:.1f}" width="{isz:.1f}" height="{isz:.1f}"/>')
        a(f'<rect x="2.5" y="2.5" width="{cw-5:.1f}" height="{ch-5:.1f}" rx="14" fill="none" stroke="#fff" stroke-width="5"/>')
        a('</g>')

# falling snow (in front of scene, sparse over cards)
for _ in range(170):
    x, y = random.uniform(0, W), random.uniform(0, H)
    inside = gx-10 < x < gx+gw+10 and gy-10 < y < gy+gh+10
    if inside and random.random() < .8:
        continue
    r = random.choice([2, 2.5, 3, 3.5, 4.5, 5.5])
    a(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff" opacity="{random.uniform(.55,.95):.2f}"/>')
for (x, y, sz) in [(205,470,26),(800,520,22),(30,1250,26),(985,1265,24),(250,1260,20),(500,1270,18),(760,1262,22)]:
    a(f'<use href="#flake" x="{x}" y="{y}" width="{sz}" height="{sz}" opacity=".85"/>')

# ---------- UI ----------
# round buttons
a('<g filter="url(#sh)"><circle cx="80" cy="84" r="50" fill="#fff"/><circle cx="944" cy="84" r="50" fill="#fff"/></g>')
a('<g fill="#1f50c2"><path d="M54 70 h14 l20-17 v62 l-20-17 h-14z" stroke="#1f50c2" stroke-width="4" stroke-linejoin="round"/></g>')
a('<g fill="none" stroke="#1f50c2" stroke-width="6" stroke-linecap="round"><path d="M96 70 q10 14 0 28"/><path d="M104 60 q20 24 0 48"/></g>')
a('<path d="M944 52 L978 84 h-10 v30 h-18 v-20 h-12 v20 h-18 v-30 h-10Z" fill="#1f50c2" stroke="#1f50c2" stroke-width="5" stroke-linejoin="round"/>')

# title
a('<g font-family="Fredoka" font-weight="700" text-anchor="middle" filter="url(#tsh)">')
a('<text x="512" y="158" font-size="122" textLength="650" lengthAdjust="spacingAndGlyphs" fill="#172463" stroke="#fff" stroke-width="18" stroke-linejoin="round" paint-order="stroke">Memory Sonoro</text>')
a('</g>')
# santa hat on the M
a('''<g transform="translate(218 52) rotate(-18)">
 <path d="M-40 26 C-30 -10 0 -40 40 -30 C60 -24 70 -6 74 14 C60 0 40 -8 34 20Z" fill="#e1262d" stroke="#7a0d12" stroke-width="3" stroke-linejoin="round"/>
 <circle cx="76" cy="18" r="13" fill="#fff" stroke="#c9d8ea" stroke-width="2"/>
 <rect x="-50" y="16" width="96" height="24" rx="12" fill="#fff" stroke="#c9d8ea" stroke-width="2"/>
</g>''')
a('<text x="512" y="226" font-family="Fredoka" font-weight="600" font-size="56" text-anchor="middle" textLength="450" lengthAdjust="spacingAndGlyphs" fill="#1e7b2f" stroke="#fff" stroke-width="11" stroke-linejoin="round" paint-order="stroke" filter="url(#shs)">Colori da Ascoltare</text>')

# ribbon banner
a('<g filter="url(#sh)">')
a('<path d="M262 262 h-58 l22 26 -22 26 h58Z" fill="url(#ribbonDark)" stroke="#5a070b" stroke-width="3" stroke-linejoin="round"/>')
a('<path d="M762 262 h58 l-22 26 22 26 h-58Z" fill="url(#ribbonDark)" stroke="#5a070b" stroke-width="3" stroke-linejoin="round"/>')
a('<rect x="248" y="246" width="528" height="74" rx="14" fill="url(#ribbon)" stroke="#6e0b10" stroke-width="3"/>')
a('<rect x="258" y="255" width="508" height="56" rx="10" fill="none" stroke="#ffd45a" stroke-width="2.5" stroke-dasharray="7 6" opacity=".85"/>')
a('</g>')
# snow on banner top
a('<path d="M252 252 C270 236 300 244 320 240 S380 232 410 240 S470 230 512 238 S600 232 640 240 S720 232 772 250 L772 258 C740 254 720 262 690 254 S600 260 560 252 S470 262 430 254 S330 262 300 254 S262 262 252 258Z" fill="#fff"/>')
# holly on banner ends
def holly(x, y, flip=1):
    return (f'<g transform="translate({x} {y}) scale({flip} 1)">'
            '<path d="M0 0 C10 -18 30 -20 44 -12 C36 -8 38 0 30 2 C24 -4 14 4 0 0Z" fill="#1f8a3b" stroke="#0d4f22" stroke-width="2"/>'
            '<path d="M0 0 C6 18 24 26 40 22 C32 16 36 8 28 4 C22 10 10 4 0 0Z" fill="#26a047" stroke="#0d4f22" stroke-width="2"/>'
            '<circle cx="-4" cy="-6" r="8" fill="#e3262e" stroke="#7a0d12" stroke-width="2"/><circle cx="6" cy="6" r="8" fill="#e3262e" stroke="#7a0d12" stroke-width="2"/><circle cx="-8" cy="8" r="7" fill="#c81d24" stroke="#7a0d12" stroke-width="2"/>'
            '</g>')
a(holly(262, 248, -1))
a(holly(762, 248, 1))
a('<text x="512" y="298" font-family="Nunito" font-weight="800" font-size="44" text-anchor="middle" fill="#fff" stroke="#6e0b10" stroke-width="2" paint-order="stroke" style="letter-spacing:.5px">Livello 9 - Natale</text>')

# counters
a('<g filter="url(#sh)"><rect x="255" y="342" width="250" height="110" rx="24" fill="#fff"/><rect x="523" y="342" width="246" height="110" rx="24" fill="#fff"/></g>')
a('<rect x="255" y="342" width="250" height="110" rx="24" fill="none" stroke="#dfe7f5" stroke-width="3"/><rect x="523" y="342" width="246" height="110" rx="24" fill="none" stroke="#dfe7f5" stroke-width="3"/>')
a('<path d="M315 360 l11 22 24 3 -18 17 5 24 -22 -12 -22 12 5 -24 -18 -17 24 -3Z" fill="#ffc927" stroke="#e39a00" stroke-width="4" stroke-linejoin="round"/>')
a('<g fill="#e9262b"><ellipse cx="590" cy="415" rx="24" ry="20"/><ellipse cx="562" cy="388" rx="9" ry="12" transform="rotate(-25 562 388)"/><ellipse cx="580" cy="371" rx="9" ry="12" transform="rotate(-8 580 371)"/><ellipse cx="602" cy="371" rx="9" ry="12" transform="rotate(8 602 371)"/><ellipse cx="619" cy="388" rx="9" ry="12" transform="rotate(25 619 388)"/></g>')
a('<g font-family="Nunito" font-weight="800" text-anchor="middle" fill="#16245e">'
  '<text x="430" y="378" font-size="21">Coppie trovate</text><text x="430" y="432" font-size="46">0/6</text>'
  '<text x="700" y="378" font-size="21">Mosse</text><text x="700" y="432" font-size="46">0</text></g>')

# bottom pill
a('<g filter="url(#sh)"><rect x="216" y="1316" width="592" height="134" rx="44" fill="#fff" opacity=".9"/>'
  '<rect x="224" y="1324" width="576" height="118" rx="38" fill="url(#pill)" stroke="#7ad38f" stroke-width="4"/></g>')
a('<image href="ear.png" x="252" y="1338" width="92" height="92"/>')
a('<g font-family="Nunito" font-weight="800" font-size="38" text-anchor="middle" fill="#fff"><text x="565" y="1374">Trova tutte le coppie</text><text x="565" y="1420">ascoltando i suoni!</text></g>')
# snow on pill top
a('<path d="M240 1328 C260 1312 290 1320 320 1316 S400 1308 440 1316 S520 1306 560 1314 S660 1306 700 1316 S770 1310 790 1330 L784 1334 C760 1326 740 1330 700 1326 S600 1330 560 1324 S470 1332 430 1324 S330 1330 300 1324 S260 1332 244 1334Z" fill="#fff"/>')

a('</svg>')

html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Fredoka;src:url(/tmp/fonts/Fredoka.ttf)}}
@font-face{{font-family:Nunito;src:url(/tmp/fonts/Nunito.ttf)}}
html,body{{margin:0;background:#000}}svg{{display:block}}
</style></head><body>{"".join(s)}</body></html>'''
open('/tmp/natale/natale.html', 'w').write(html)
print("cards", gx, gy, cw, ch)
