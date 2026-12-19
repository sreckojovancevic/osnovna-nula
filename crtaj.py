#!/usr/bin/env python3
"""Osnovna Nula: generiše 9 tabli stripa kao SVG (čist crtež, ista paleta i junak)."""
import math, random, os

W, H, CAP = 800, 620, 130          # tabla, visina opisa ispod crteža
DH = H - CAP                       # visina crteža
PAPIR, MASTILO, NULA, TOPLO, SIVO = "#f7f3ea", "#1f2430", "#6d28d9", "#d97706", "#9aa1ad"
FONT = "DejaVu Sans, Noto Sans, Arial, sans-serif"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "table")
random.seed(7)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def tekst(x, y, s, size=16, fill=MASTILO, anchor="start", weight="normal", style="normal"):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}" font-weight="{weight}" font-style="{style}">{esc(s)}</text>')


def prelomi(s, n):
    reci, red, out = s.split(), "", []
    for r in reci:
        if len(red) + len(r) + 1 > n:
            out.append(red); red = r
        else:
            red = (red + " " + r).strip()
    if red: out.append(red)
    return out


def cuvar(x, y, s=1.0, okrenut=1, ruka=None):
    """Čuvar kapije: ogrtač sa kapuljačom, štap sa prstenom (nula) na vrhu."""
    k = lambda dx, dy: (x + okrenut * dx * s, y + dy * s)
    p = []
    # ogrtač
    a, b, c, d, e = k(-28, 0), k(28, 0), k(14, -78), k(-14, -78), k(0, -96)
    p.append(f'<path d="M{a[0]},{a[1]} L{b[0]},{b[1]} L{c[0]},{c[1]} Q{e[0]},{e[1] - 10*s} {d[0]},{d[1]} Z" '
             f'fill="{PAPIR}" stroke="{MASTILO}" stroke-width="{2.5*s}" stroke-linejoin="round"/>')
    # kapuljača i lice u senci
    h = k(0, -84)
    p.append(f'<circle cx="{h[0]}" cy="{h[1]}" r="{15*s}" fill="{MASTILO}"/>')
    o1, o2 = k(4, -86), k(9, -86)
    p.append(f'<circle cx="{o1[0]}" cy="{o1[1]}" r="{1.8*s}" fill="{PAPIR}"/><circle cx="{o2[0]}" cy="{o2[1]}" r="{1.8*s}" fill="{PAPIR}"/>')
    # štap
    s1, s2 = k(34, 0), k(34, -120)
    p.append(f'<line x1="{s1[0]}" y1="{s1[1]}" x2="{s2[0]}" y2="{s2[1]}" stroke="{MASTILO}" stroke-width="{3*s}" stroke-linecap="round"/>')
    r = k(34, -132)
    p.append(f'<circle cx="{r[0]}" cy="{r[1]}" r="{11*s}" fill="none" stroke="{NULA}" stroke-width="{3.5*s}"/>')
    # ruka do štapa ili ispružena
    r1 = k(8, -60)
    r2 = k(34, -66) if ruka is None else (ruka[0], ruka[1])
    p.append(f'<line x1="{r1[0]}" y1="{r1[1]}" x2="{r2[0]}" y2="{r2[1]}" stroke="{MASTILO}" stroke-width="{2.5*s}" stroke-linecap="round"/>')
    return "\n".join(p)


def oblacic(x, y, w, h, s, rep_x, rep_y):
    lines = prelomi(s, int(w / 9))
    p = [f'<path d="M{x+20},{y+h} L{rep_x},{rep_y} L{x+44},{y+h} Z" fill="#fff" stroke="{MASTILO}" stroke-width="2"/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#fff" stroke="{MASTILO}" stroke-width="2"/>',
         f'<rect x="{x+18}" y="{y+h-3}" width="28" height="6" fill="#fff"/>']
    for i, l in enumerate(lines):
        p.append(tekst(x + w / 2, y + 24 + i * 20, l, 15, anchor="middle", style="italic"))
    return "\n".join(p)


def strela(x1, y1, x2, y2, boja=MASTILO, sir=2.5, glava=10):
    ug = math.atan2(y2 - y1, x2 - x1)
    a = (x2 - glava * math.cos(ug - 0.4), y2 - glava * math.sin(ug - 0.4))
    b = (x2 - glava * math.cos(ug + 0.4), y2 - glava * math.sin(ug + 0.4))
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{boja}" stroke-width="{sir}" stroke-linecap="round"/>'
            f'<path d="M{a[0]:.1f},{a[1]:.1f} L{x2:.1f},{y2:.1f} L{b[0]:.1f},{b[1]:.1f}" fill="none" stroke="{boja}" stroke-width="{sir}" stroke-linecap="round" stroke-linejoin="round"/>')


def tabla(br, naslov, opis, telo, tamno=False):
    poz = "#1b1f2a" if tamno else PAPIR
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
         f'<rect width="{W}" height="{H}" fill="{PAPIR}"/>',
         f'<rect x="12" y="12" width="{W-24}" height="{DH-12}" rx="6" fill="{poz}" stroke="{MASTILO}" stroke-width="3"/>',
         f'<g>{telo}</g>',
         f'<rect x="12" y="{DH+8}" width="{W-24}" height="{CAP-20}" rx="6" fill="#fff" stroke="{MASTILO}" stroke-width="2"/>',
         tekst(30, DH + 36, f"{br}  ·  {naslov}", 18, weight="bold", fill=NULA)]
    for i, l in enumerate(prelomi(opis, 88)):
        p.append(tekst(30, DH + 60 + i * 20, l, 15))
    p.append("</svg>")
    return "\n".join(p)


def nula_sa_tackom(cx, cy, r, zraci=True):
    p = []
    if zraci:
        for i in range(36):
            u = i * math.pi / 18
            p.append(f'<line x1="{cx + (r+14)*math.cos(u):.1f}" y1="{cy + (r+14)*math.sin(u):.1f}" '
                     f'x2="{cx + (r+60+12*(i%2))*math.cos(u):.1f}" y2="{cy + (r+60+12*(i%2))*math.sin(u):.1f}" '
                     f'stroke="{SIVO}" stroke-width="1.5" stroke-dasharray="4 6"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{MASTILO}" stroke-width="4"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="{r-14}" fill="none" stroke="{NULA}" stroke-width="1.5" opacity=".5"/>')
    p.append(f'<circle cx="{cx}" cy="{cy}" r="9" fill="{NULA}"/>')
    return "\n".join(p)


T = []

# ALFA
telo = nula_sa_tackom(430, 235, 130)
telo += tekst(40, 60, "ALFA", 34, weight="bold", fill=NULA)
telo += cuvar(120, 455, 1.15)
telo += oblacic(25, 170, 210, 70, "Ni ja ne znam šta je. Znam da je bio prvi.", 112, 340)
T.append(("Alfa", "Na početku je ono što ne znamo. Neki ga zovu Bog, neki Alfa, neki praznina, šunja, reč iz koje je nula dobila ime. Tu je bio prvi kalup.", telo))

# 1 KUTIJA
x0, y0, a, d = 250, 130, 260, 70
kut = [f'<path d="M{x0},{y0} L{x0+d},{y0-d*0.6} L{x0+a+d},{y0-d*0.6} L{x0+a},{y0} Z" fill="#ece6d8" stroke="{MASTILO}" stroke-width="3" stroke-linejoin="round"/>',
       f'<path d="M{x0+a},{y0} L{x0+a+d},{y0-d*0.6} L{x0+a+d},{y0+a-d*0.6} L{x0+a},{y0+a} Z" fill="#e2dccd" stroke="{MASTILO}" stroke-width="3" stroke-linejoin="round"/>',
       f'<rect x="{x0}" y="{y0}" width="{a}" height="{a}" fill="#fff" stroke="{MASTILO}" stroke-width="3"/>']
for i in range(170):
    xx, yy = x0 + 14 + random.random() * (a - 40), y0 + 22 + random.random() * (a - 30)
    sz = 9 + random.random() * 9
    s = random.choice(["n", "n+1", "7", "3", "0", "1", "9", "n+1", "4", "2"])
    kut.append(tekst(round(xx, 1), round(yy, 1), s, round(sz, 1), fill=NULA if s == "n+1" else MASTILO))
kut.append(tekst(x0 + a / 2, y0 + a + 32, "1 cm³", 20, anchor="middle", weight="bold"))
telo = "".join(kut) + cuvar(670, 450, 1.0, -1)
telo += oblacic(585, 210, 190, 64, "Gužva! Ne može da se diše.", 662, 345)
T.append(("Kutija", "Pravilo n + 1 nema kraj. Kutija ima: oko 10⁶⁶ razlikovljivih zapisa u 1 cm³. Posle toga brojevi ne nestaju, ali više nema mesta da budu različiti.", telo))

# 2 CESMA I ODVOD
cx, cy = 450, 250
p = []
for i, rx in enumerate([300, 240, 185, 135, 92, 58, 32]):
    ry = rx * 0.42
    p.append(f'<ellipse cx="{cx}" cy="{cy + (7-i)*3}" rx="{rx}" ry="{ry:.1f}" fill="none" stroke="{MASTILO}" stroke-width="{1.2 + i*0.35:.2f}" opacity="{0.35 + i*0.09:.2f}"/>')
p.append(f'<ellipse cx="{cx}" cy="{cy}" rx="16" ry="7" fill="{MASTILO}"/>')
for k in range(6):
    u0 = k * math.pi / 3
    pts = []
    for j in range(40):
        t = j / 39
        r = 290 * (1 - t) + 18 * t
        u = u0 + 2.2 * t
        pts.append((cx + r * math.cos(u), cy + 0.42 * r * math.sin(u)))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts[:-6])
    p.append(f'<path d="{d}" fill="none" stroke="{NULA}" stroke-width="2.2" opacity=".8"/>')
    (xa, ya), (xb, yb) = pts[-8], pts[-6]
    p.append(strela(xa, ya, xb, yb, NULA, 2.2, 9))
    for j in (6, 14, 22):
        p.append(f'<circle cx="{pts[j][0]:.1f}" cy="{pts[j][1]:.1f}" r="3" fill="{TOPLO}"/>')
telo = "".join(p) + cuvar(95, 455, 1.0, 1, ruka=(150, 360))
telo += tekst(cx, 420, "Osnovna Nula", 22, anchor="middle", weight="bold", fill=NULA)
T.append(("Česma i odvod", "Gde se materija previše zgusne, prostor počinje da teče ka tom mestu, kao voda ka odvodu. Tu se otvara Osnovna Nula. Vi je zovete crna rupa.", telo))

# 3 KAPIJA
cx, cy = 470, 245
p = [f'<circle cx="{cx}" cy="{cy}" r="150" fill="none" stroke="{NULA}" stroke-width="6" opacity=".35"/>',
     f'<circle cx="{cx}" cy="{cy}" r="138" fill="none" stroke="{NULA}" stroke-width="3"/>',
     f'<circle cx="{cx}" cy="{cy}" r="120" fill="{MASTILO}"/>']
for u in [0.3, 1.2, 2.0, 2.9, 3.8, 4.6, 5.5]:
    p.append(strela(cx + 230*math.cos(u), cy + 210*math.sin(u), cx + 158*math.cos(u), cy + 150*math.sin(u), MASTILO, 2.5))
# strela napolje, precrtana
p.append(strela(cx + 60, cy - 20, cx + 200, cy - 120, SIVO, 2, 10))
p.append(f'<path d="M{cx+148},{cy-92} l18,18 M{cx+166},{cy-92} l-18,18" stroke="#b91c1c" stroke-width="4" stroke-linecap="round"/>')
p.append(tekst(cx, cy + 6, "horizont", 18, fill=PAPIR, anchor="middle", style="italic"))
telo = "".join(p) + cuvar(130, 455, 1.2)
telo += oblacic(25, 175, 200, 64, "Ovuda se ulazi. Izlaza nema.", 122, 330)
T.append(("Kapija", "Na ivici Osnovne Nule je kapija, horizont. Tu tok postaje brži od svetlosti, pa niko ne može da pliva uzvodno. Kapija propušta samo unutra.", telo))

# 4 DRUGA STRANA
p = []
# levo: istrošeni oblici
frag = [(120, 170, "M0,0 l40,-10 l15,35 l-30,25 z"), (190, 250, "M0,0 l50,5 l-10,40 l-45,-15 z"),
        (110, 300, "M0,0 l30,-30 l30,30 l-15,10 l-15,-10 l-15,10 z"), (200, 140, "M0,0 l45,0 l-20,45 z"),
        (150, 380, "M0,0 l60,0 l-5,25 l-50,0 z")]
for x, y, d in frag:
    p.append(f'<path d="{d}" transform="translate({x},{y}) rotate({random.randint(-30, 30)})" fill="#e2dccd" stroke="{MASTILO}" stroke-width="2.5" stroke-linejoin="round"/>')
p.append(tekst(170, 450, "otpad", 18, anchor="middle", style="italic"))
p.append(strela(290, 260, 370, 260, MASTILO, 3, 14))
# desno: osnovni elementi u redovima
boje = [NULA, TOPLO, MASTILO, "#0f766e"]
for red in range(6):
    for kol in range(8):
        r = 6 + (red % 3) * 3
        p.append(f'<circle cx="{530 + kol*30}" cy="{110 + red*52}" r="{r}" fill="{boje[(red + kol) % 4]}" opacity=".85"/>')
p.append(f'<line x1="500" y1="420" x2="770" y2="420" stroke="{MASTILO}" stroke-width="3"/>')
p.append(tekst(635, 450, "osnovni elementi", 18, anchor="middle", style="italic"))
telo = "".join(p) + cuvar(430, 455, 1.05)
T.append(("Druga strana", "Iza kapije niko nije bio. Zamišljam radionicu: ono što je ušlo kao otpad razlaže se u osnovne elemente, spremne da opet budu građa.", telo))

# 5 ZID U NOCI (tamna tabla)
p = []
for i in range(60):
    p.append(f'<circle cx="{random.randint(30, 770)}" cy="{random.randint(30, 200)}" r="{random.choice([1, 1, 1.5, 2])}" fill="#e5e7eb" opacity=".7"/>')
# put
p.append(f'<path d="M140,{DH-4} L380,250 L420,250 L660,{DH-4} Z" fill="#2a2f3d"/>')
p.append(f'<path d="M400,{DH-4} L400,250" stroke="#e5e7eb" stroke-width="3" stroke-dasharray="18 16"/>')
# tanak zid
p.append(f'<rect x="300" y="150" width="200" height="105" fill="#cbd5e1" opacity=".22" stroke="#e5e7eb" stroke-width="1.5"/>')
p.append(tekst(400, 140, "sledeći prasak", 16, fill="#e5e7eb", anchor="middle", style="italic"))
# kroz zid: prolaze ljubičasti, odbijaju se sivi
for x, y in [(360, 200), (410, 185), (450, 215)]:
    p.append(f'<circle cx="{x}" cy="{y}" r="7" fill="#a78bfa"/>')
    p.append(strela(x, y + 40, x, y + 12, "#a78bfa", 2, 8))
for x, y in [(330, 235), (470, 240), (390, 232)]:
    p.append(f'<rect x="{x}" y="{y}" width="10" height="10" fill="{SIVO}" transform="rotate(20 {x} {y})"/>')
    p.append(strela(x + 5, y + 14, x - 10, y + 50, SIVO, 1.5, 7))
# kabina: retrovizor i komandna tabla
p.append(f'<rect x="330" y="28" width="140" height="48" rx="10" fill="#0f131c" stroke="#e5e7eb" stroke-width="2.5"/>')
p.append(f'<line x1="400" y1="12" x2="400" y2="28" stroke="#e5e7eb" stroke-width="3"/>')
for i in range(12):
    u = i * math.pi / 6
    p.append(f'<line x1="400" y1="52" x2="{400 + 16*math.cos(u):.1f}" y2="{52 + 11*math.sin(u):.1f}" stroke="{TOPLO}" stroke-width="2"/>')
p.append(tekst(400, 98, "retrovizor: prošli prasak", 13, fill="#e5e7eb", anchor="middle"))
p.append(f'<path d="M12,{DH-70} Q400,{DH-150} 788,{DH-70} L788,{DH} L12,{DH} Z" fill="#0f131c" stroke="#e5e7eb" stroke-width="2"/>')
p.append(f'<circle cx="230" cy="{DH-40}" r="34" fill="none" stroke="#e5e7eb" stroke-width="3"/>')
p.append(tekst(600, DH - 30, "farovi: isključeni", 14, fill=SIVO, anchor="middle", style="italic"))
T.append(("Zid u noći", "Iza je prošli prasak, u retrovizoru. Ispred je mrak i tanak zid. Kroz njega prolazi samo ono što odgovara pravilima sledećeg sveta; ostalo se vraća u elemente. Delovi tebe mogu da prođu.", "".join(p), True))

# 6 CESMA
cx, cy = 400, 235
p = [f'<circle cx="{cx}" cy="{cy}" r="38" fill="#fff" stroke="{TOPLO}" stroke-width="3"/>']
for i in range(48):
    u = i * math.pi / 24 + random.random() * 0.05
    r1, r2 = 46, 110 + random.random() * 120
    p.append(f'<line x1="{cx + r1*math.cos(u):.1f}" y1="{cy + r1*math.sin(u)*0.85:.1f}" x2="{cx + r2*math.cos(u):.1f}" y2="{cy + r2*math.sin(u)*0.85:.1f}" stroke="{TOPLO}" stroke-width="1.6" opacity=".7"/>')
    if i % 2 == 0:
        p.append(f'<circle cx="{cx + (r2+10)*math.cos(u):.1f}" cy="{cy + (r2+10)*math.sin(u)*0.85:.1f}" r="{random.choice([3, 4, 5])}" fill="{random.choice([NULA, MASTILO, "#0f766e"])}"/>')
# toplota (kamata) iznad nastalih zvezda
for x, y in [(120, 130), (680, 120)]:
    p.append(f'<circle cx="{x}" cy="{y}" r="10" fill="{TOPLO}"/>')
    for k in range(3):
        p.append(f'<path d="M{x-12+k*12},{y-16} q6,-8 0,-16 q-6,-8 0,-16" fill="none" stroke="#b91c1c" stroke-width="1.6" opacity=".7"/>')
# knjiga: dug | imetak
p.append(f'<rect x="40" y="320" width="190" height="110" rx="6" fill="#fff" stroke="{MASTILO}" stroke-width="2.5"/>')
p.append(f'<line x1="135" y1="330" x2="135" y2="396" stroke="{MASTILO}" stroke-width="1.5"/>')
p.append(tekst(87, 350, "dug", 15, anchor="middle", weight="bold"))
p.append(tekst(183, 350, "imetak", 15, anchor="middle", weight="bold"))
p.append(tekst(87, 380, "−", 26, anchor="middle"))
p.append(tekst(183, 380, "+", 26, anchor="middle"))
p.append(tekst(135, 418, "zbir = 0", 15, anchor="middle", fill=NULA, weight="bold"))
telo = "".join(p) + cuvar(712, 455, 1.0, -1)
T.append(("Česma", "Na drugoj strani zida izlaze sveži elementi: novi Veliki prasak, bela rupa. Svet počinje kao kredit, sa niskom entropijom. Svaka gradnja posle toga plaća kamatu u toploti.", telo))

# 7 KALUP
p = []
# centralni kalup
p.append(f'<rect x="270" y="45" width="260" height="110" rx="18" fill="#fff" stroke="{NULA}" stroke-width="3" stroke-dasharray="10 6"/>')
p.append(strela(290, 100, 350, 100, NULA, 3, 11))
p.append(f'<circle cx="400" cy="100" r="28" fill="none" stroke="{MASTILO}" stroke-width="3"/>')
p.append(strela(450, 100, 510, 100, TOPLO, 3, 11))
p.append(tekst(320, 140, "ulaz", 13, anchor="middle"))
p.append(tekst(400, 140, "gradnja", 13, anchor="middle"))
p.append(tekst(480, 140, "izlaz", 13, anchor="middle"))
# četiri nosača
nos = []
def okvir(x, ime):
    nos.append(f'<rect x="{x}" y="200" width="170" height="210" rx="10" fill="#fff" stroke="{MASTILO}" stroke-width="2"/>')
    nos.append(tekst(x + 85, 395, ime, 15, anchor="middle", weight="bold"))
    nos.append(strela(x + 15, 360, x + 55, 360, NULA, 2.2, 8))
    nos.append(strela(x + 115, 360, x + 155, 360, TOPLO, 2.2, 8))
for x, ime in [(30, "dah"), (215, "ćelija"), (400, "plamen"), (585, "zvezda")]:
    okvir(x, ime)
# dah: pluća
nos.append(f'<path d="M100,250 q-40,10 -35,70 q20,15 35,-5 z M130,250 q40,10 35,70 q-20,15 -35,-5 z" fill="#fde7e7" stroke="{MASTILO}" stroke-width="2"/>')
nos.append(f'<line x1="115" y1="220" x2="115" y2="262" stroke="{MASTILO}" stroke-width="3"/>')
# celija
nos.append(f'<ellipse cx="300" cy="285" rx="58" ry="42" fill="#e6f4f1" stroke="{MASTILO}" stroke-width="2"/><circle cx="310" cy="280" r="14" fill="#0f766e" opacity=".7"/>')
# plamen
nos.append(f'<rect x="470" y="300" width="30" height="40" fill="#fff" stroke="{MASTILO}" stroke-width="2"/><path d="M485,298 q-22,-30 0,-70 q22,40 0,70 z" fill="#fde68a" stroke="{TOPLO}" stroke-width="2"/>')
# zvezda
nos.append(f'<circle cx="670" cy="285" r="26" fill="#fde68a" stroke="{TOPLO}" stroke-width="2"/>')
for i in range(12):
    u = i * math.pi / 6
    nos.append(f'<line x1="{670+32*math.cos(u):.1f}" y1="{285+32*math.sin(u):.1f}" x2="{670+46*math.cos(u):.1f}" y2="{285+46*math.sin(u):.1f}" stroke="{TOPLO}" stroke-width="2"/>')
telo = "".join(p) + "".join(nos)
T.append(("Kalup", "Udišeš i izdišeš. Jedeš i vraćaš. Plamen postoji samo dok kroz njega teče. Zvezda sagoreva i zrači. Svuda isti obrazac: ulaz, gradnja, izlaz. Isti kalup na različitim nosačima.", telo))

# OMEGA
telo = nula_sa_tackom(400, 220, 130)
telo += tekst(760, 60, "OMEGA", 34, weight="bold", fill=NULA, anchor="end")
telo += cuvar(640, 465, 0.75, -1)
telo += oblacic(420, 300, 200, 64, "Šta je iza poslednje kapije, ne znam ni ja.", 622, 395)
T.append(("Omega", "Na kraju je isto ono s čim smo počeli: ono što ne znamo. Možda je sve ovo otisak prvog kalupa, utisnut u svaku nulu. A možda je pitanje veće od svakog odgovora.", telo))

os.makedirs(OUT, exist_ok=True)
for i, t in enumerate(T):
    naslov, opis, telo = t[0], t[1], t[2]
    tamno = len(t) > 3 and t[3]
    br = ["α", "1", "2", "3", "4", "5", "6", "7", "Ω"][i]
    with open(os.path.join(OUT, f"{i:02d}_{naslov.lower().replace(' ', '_').replace('č','c').replace('ć','c').replace('š','s').replace('ž','z').replace('đ','dj')}.svg"), "w", encoding="utf-8") as f:
        f.write(tabla(br, naslov, opis, telo, tamno))
print("\n".join(sorted(os.listdir(OUT))))
