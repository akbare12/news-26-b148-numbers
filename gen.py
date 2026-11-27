"""gen.py — NEWS-26 b148, layout V144 (hero band + twin heroes + card grid).
Renders entry.png (1024x1024, <=1 MiB) from the verified 26 Nov 2026 canon.
All numbers/text are written fresh in this session. Run: python3 gen.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FD = "/usr/share/fonts/truetype/dejavu/"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# ---------- palette ----------
NAVY = (13, 27, 62)
NAVY2 = (24, 48, 96)
GOLD = (212, 175, 55)
CREAM = (250, 246, 236)
PAPER = (255, 255, 255)
INK = (18, 22, 30)
MUTED = (90, 96, 110)
RED = (178, 34, 34)
TEAL = (0, 110, 110)
SKY = (70, 130, 180)
LAND = (46, 139, 87)
OCEAN = (198, 226, 240)
SAND = (238, 232, 213)
LINE = (200, 205, 215)

TEXT = []   # (x0,y0,x1,y1,label,allow_art)
ART = []    # (x0,y0,x1,y1,label)
PANELS = []
ALL_TEXT = []


def fnt(sz, bold=False):
    return ImageFont.truetype(FD + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), sz)


def reg_panel(box, label):
    for b, l in PANELS:
        assert not (box[0] < b[2] and box[2] > b[0] and box[1] < b[3] and box[3] > b[1]), \
            "panel overlap: %s vs %s" % (label, l)
    PANELS.append((box, label))


def reg_art(box, label):
    ART.append((box[0], box[1], box[2], box[3], label))


def reg_text(box, label, allow=None):
    TEXT.append((box[0], box[1], box[2], box[3], label, allow))


def wrap(text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if f.getlength(t) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    assert " ".join(lines) == " ".join(text.split()), "wrap lost text: %r -> %r" % (text, lines)
    return lines


def draw_para(d, x, y, text, f, fill, parent, max_w, leading=None, allow=None, label=""):
    if leading is None:
        leading = int(f.size * 1.28)
    ALL_TEXT.append(text)
    lines = wrap(text, f, max_w)
    yy = y
    for ln in lines:
        bb = d.textbbox((x, yy), ln, font=f)
        assert bb[0] >= parent[0] + 2 and bb[1] >= parent[1] + 2 and \
            bb[2] <= parent[2] - 2 and bb[3] <= parent[3] - 2, \
            "text outside parent %s: %r bbox=%s parent=%s" % (label, ln, bb, parent)
        d.text((x, yy), ln, font=f, fill=fill)
        reg_text(bb, label or ln, allow)
        yy += leading
    return yy


def chip(d, x, y, text, f, bg, fg, parent, label):
    tw = int(f.getlength(text))
    box = (x, y, x + tw + 12, y + f.size + 8)
    assert box[0] >= parent[0] + 2 and box[1] >= parent[1] + 2 and \
        box[2] <= parent[2] - 2 and box[3] <= parent[3] - 2, "chip outside parent: %s" % label
    d.rounded_rectangle(box, radius=4, fill=bg)
    reg_art(box, label)
    bb = d.textbbox((x + 6, y + 4), text, font=f)
    d.text((x + 6, y + 4), text, font=f, fill=fg)
    reg_text(bb, "chip:" + text, allow=label)
    ALL_TEXT.append(text)
    return box


# ---------- content (kanon 26 Nov 2026, terverifikasi) ----------
TIMELINE = [
    "10:00 NYC wind warning",
    "Sat 08:30 parade moves",
    "UKMTO blast west of Dubai",
    "STOXX rebounds in Europe",
    "Kyiv mall hit overnight",
]
for t in TIMELINE:
    assert len(t) <= 28, "timeline item too long: %r (%d)" % (t, len(t))

HERO1 = {
    "kicker": "HERO 1  |  NEW YORK  |  [C]",
    "title": "MACY'S 100TH PARADE POSTPONED",
    "deck": "Thanksgiving parade delayed by a huge East Coast storm — the first weather postponement ever. Balloons were grounded as gusts hit 60 mph.",
    "why": "WHY IT MATTERS: America's most-watched parade stops for weather for the first time in a century.",
    "badges": ["100TH PARADE", "60 MPH GUSTS", "SAT 28 NOV 08:30 ET"],
}
HERO2 = {
    "kicker": "HERO 2  |  STRAIT OF HORMUZ  |  [CL]",
    "title": "IRGC CLAIMS 2 TANKERS HIT BY MINES",
    "deck": "A supertanker carrying 2M barrels was said ablaze near Khasab after hitting sea mines. The claim is unverified; no ship names were given.",
    "why": "WHY IT MATTERS: The war widens at the oil chokepoint.",
    "badges": ["2M BARRELS", "BRENT $93.8"],
}
HERO3 = {
    "kicker": "HERO 3  |  GLOBAL MARKETS  |  [C]",
    "title": "TRUMP TARIFFS: MARKETS REBOUND",
    "deck": "Stocks rally as the new levies look milder than feared — no stacking on top of July tariffs, and no nasty surprises in the details.",
    "why": "WHY IT MATTERS: The salvo lands softer than feared.",
    "badges": ["14 PARTNERS", "20% CHINA", "STOXX +1.6%"],
}

CARDS = [
    ("[C]", "MIDDLE EAST", "GAZA",
     "Airstrike kills Hamas education deputy",
     "Khaled Abu Nada and his wife dead in Deir al-Balah; 9 killed overnight.",
     "9 KILLED · 3RD NIGHT"),
    ("[C]", "EUROPE", "KYIV",
     "Ballistic missiles hit Kyiv mall",
     "7 wounded in Desnianskyi; 113 drones in the overnight assault.",
     "7 WOUNDED · 113 DRONES"),
    ("[C]", "ASIA", "BOGOR",
     "Illegal gold mine floods in Bogor",
     "13 dead, 13 missing, about 100 m underground after heavy rain.",
     "13 DEAD · 13 MISSING"),
    ("[R]", "MIDDLE EAST", "NETANYAHU",
     "Judge urges bribery charge dropped",
     "Court suggests prosecutors drop Case 4000, the sole bribery count.",
     "CASE 4000"),
    ("[C]", "ASIA", "NORTH KOREA",
     "Kim tours nuclear-material plant",
     "Kim Jong Un urges wider use of tactical nuclear weapons.",
     "TACTICAL PUSH"),
    ("[C]", "N. AMERICA", "SPACEX",
     "FCC clears 1M orbital data satellites",
     "Starmind approval Nov 25 lets SpaceX fly AI chips in orbit.",
     "1M SATELLITES"),
    ("[C]", "EUROPE", "UNITED KINGDOM",
     "Net migration falls to 77,000",
     "Lowest since 1997 outside the pandemic, ONS data show.",
     "77,000 · LOWEST SINCE 1997"),
    ("[C]", "EUROPE", "RUSSIA",
     "Record post-Soviet military budget",
     "Moscow approves its biggest defence budget since the Soviet era.",
     "RECORD BUDGET"),
    ("[C]", "ASIA", "BANGKOK",
     "Oil depot blast injures 7",
     "Blast at a Bangkok oil depot triggers evacuation; fire out in 30 min.",
     "7 INJURED"),
    ("[C]", "EUROPE", "GERMANY",
     "2 Iraqis held over synagogue plot",
     "Arrests in Cologne and Heidelberg over a planned March attack.",
     "2 SUSPECTS HELD"),
]

ALSO = [
    ("[C]", "Eisenkot seals first Israel coalition deal"),
    ("[C]", "Merz warns Russia ambitions go beyond Ukraine"),
    ("[R]", "UK airbases on drone-threat alert"),
    ("[C]", "Norse Atlantic halts all flights, warns of bankruptcy"),
    ("[C]", "Poundland in administration, 11,000 jobs at risk"),
    ("[C]", "Malaysia sues Google for $146m"),
    ("[C]", "Kenya court blocks US-backed Ebola facility"),
    ("[R]", "Belarus offers flight for Zelensky to Moscow; he declines"),
    ("[CL]", 'Kushner calls Putin "grandmaster of politics"'),
    ("[C]", "Estonia decides to shut its border"),
    ("[C]", "Copernicus: longest stretch above 2°C warming"),
    ("[R]", "Nvidia halts AI server shipments to 4 nations"),
    ("[C]", "US Bitcoin funds hit record $4.94bn"),
    ("[C]", "UN rights chief Turk warns of atrocity risk in Gaza"),
    ("[C]", "OPEC+ to meet 29 Nov on 2027 output"),
    ("[C]", "Wall Street shut for Thanksgiving; futures edge up"),
    ("[C]", "Gold eases to $3,572 an ounce"),
    ("[C]", "NYC mayor Mamdani to miss Sat parade for foot surgery"),
    ("[C]", "NBC airs 2025 parade Thu; live parade Sat"),
    ("[C]", "Balloons inflated Wed, deflated; no second inflation"),
    ("[C]", "UKMTO: blast near tanker 50nm west of Dubai, crew safe"),
    ("[CL]", "Saudi defences down 2 missiles headed for Riyadh — 25 Nov"),
    ("[CL]", "Ras Tanura refinery claimed hit; 4 drones downed — 25 Nov"),
    # 5 replacements below: verified real 26 Nov stories (loop b148, 27 Nov);
    # the five banned-date items they replace live ONLY in DATE CHECK now.
    ("[C]", "De Cos picked as next ECB president"),
    ("[C]", "Guinea-Bissau junta delays vote to 2028"),
    ("[C]", "NATO sends AWACS to watch Polish airspace"),
    ("[C]", "Diesel tanker sinks off Ibiza, 1 dead"),
    ("[C]", "Bank of Korea raises rates to 3.25%"),
    ("[C]", "Kharkiv strike kills couple, 37 and 38, in flat"),
    ("[C]", "Kryvyi Rih strikes wound 18"),
    ("[C]", "Savasleyka airbase: 5 aircraft damaged"),
    ("[C]", "Subkhankulovo pump station burns, 1,300 km away"),
    ("[C]", "Philadelphia's oldest Thanksgiving parade also off"),
    ("[C]", "NYC wind warning from 10:00 Thu; balloons grounded over 23 mph"),
    ("[CL]", "UKMTO Warning 223-26: attack 18nm east of Khasab — 25 Nov"),
    ("[CL]", "Houthis claim strike on Riyadh financial district — 25 Nov"),
    ("[C]", "Dollar flat at 103.71; MSCI global up 0.4%"),
]
assert len(ALSO) == 37, "ALSO must be 37, got %d" % len(ALSO)
assert len(CARDS) == 10, "cards must be 10"

# pins: (number, x, y, legend text) — local coords inside map panel (318x290)
PINS = [
    (1, 92, 78, "NEW YORK — Macy's parade"),
    (2, 248, 100, "HORMUZ — tanker mines"),
    (3, 220, 62, "KYIV — missile strike"),
    (4, 236, 94, "GAZA — deadly strikes"),
    (5, 294, 173, "BOGOR — mine flood"),
    (6, 186, 58, "LONDON — migration low"),
    (7, 280, 128, "BANGKOK — oil depot blast"),
    (8, 202, 60, "BERLIN — synagogue plot"),
]
for i in range(len(PINS)):
    for j in range(i + 1, len(PINS)):
        dx = PINS[i][1] - PINS[j][1]
        dy = PINS[i][2] - PINS[j][2]
        assert (dx * dx + dy * dy) ** 0.5 >= 12, "pins %d and %d too close" % (PINS[i][0], PINS[j][0])

LAND_POLYS = [
    [(18, 70), (70, 48), (130, 55), (148, 85), (125, 118), (95, 140), (60, 128), (28, 100)],  # N America
    [(128, 30), (158, 24), (163, 44), (138, 48)],  # Greenland
    [(92, 152), (128, 146), (148, 182), (132, 232), (108, 212), (92, 178)],  # S America
    [(172, 58), (208, 46), (228, 62), (222, 88), (198, 96), (178, 80)],  # Europe
    [(178, 112), (218, 106), (242, 132), (232, 182), (202, 196), (182, 162)],  # Africa
    [(226, 86), (250, 80), (256, 106), (236, 116), (224, 102)],  # Middle East
    [(236, 44), (300, 38), (316, 68), (300, 112), (272, 132), (252, 104), (236, 76)],  # Asia
    [(262, 120), (292, 116), (288, 150), (268, 148)],  # SE Asia wedge
    [(282, 168), (306, 170), (304, 178), (282, 176)],  # JAVA — must exist (Bogor pin)
    [(268, 208), (306, 202), (312, 232), (280, 244), (264, 224)],  # Australia
]

DATE_CHECK = [
    "DATE CHECK — NOT 26 NOV: COP31 failed (22 Nov) · Shenzhou-24 launch (25 Nov) · Cairo tanker, 31 killed (25 Nov)",
    "Cartagena hostages freed (25 Nov) · Australia-Solomon pact (25 Nov) · UK energy +26% (25 Nov) · Huawei convicted (24 Nov)",
]
REGIONS = "REGIONS: North America · Middle East · Europe · Asia · Southeast Asia · East Asia · South Asia · Africa · Oceania · South America"


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # ===== masthead (0..64) =====
    mh = (0, 0, W, 64)
    reg_panel(mh, "masthead")
    d.rectangle(mh, fill=NAVY)
    d.rectangle((0, 60, W, 64), fill=GOLD)
    draw_para(d, 16, 10, "THE WORLD IN ONE PAGE", fnt(24, True), (255, 255, 255), mh, 560, label="masthead-title")
    draw_para(d, 16, 40, "50 STORIES · 10 REGIONS · NEWS-IMAGE-20261126", fnt(11, True), GOLD, mh, 560, label="masthead-sub")
    draw_para(d, 640, 12, "THURSDAY 26 NOVEMBER 2026", fnt(17, True), (255, 255, 255), mh, 368, label="masthead-date")
    draw_para(d, 640, 38, "THE DAY THE PARADE STOPPED", fnt(10), (200, 210, 230), mh, 368, label="masthead-tag")

    # ===== timeline strip (68..92) =====
    tl = (0, 68, W, 92)
    reg_panel(tl, "timeline")
    d.rectangle(tl, fill=(232, 236, 244))
    tx = 16
    bb = d.textbbox((tx, 74), "TIMELINE:", font=fnt(11, True))
    d.text((tx, 74), "TIMELINE:", font=fnt(11, True), fill=NAVY)
    reg_text(bb, "timeline-label")
    tx = bb[2] + 10
    for i, item in enumerate(TIMELINE):
        f = fnt(11)
        ALL_TEXT.append(item)
        bb = d.textbbox((tx, 74), item, font=f)
        assert bb[2] <= W - 12, "timeline overflow: %r" % item
        d.text((tx, 74), item, font=f, fill=INK)
        reg_text(bb, "timeline:" + item)
        tx = bb[2] + 22
        if i < len(TIMELINE) - 1:
            d.ellipse((tx - 13, 80, tx - 7, 86), fill=GOLD)

    # ===== HERO 1 full-width band (96..272) =====
    h1 = (12, 96, 1012, 272)
    reg_panel(h1, "hero1")
    d.rectangle(h1, fill=PAPER, outline=NAVY, width=2)
    # art zone (24..320, 108..260): balloon + skyline, on main canvas, registered
    ax0, ay0, ax1, ay1 = 24, 108, 320, 260
    d.rectangle((ax0, ay0, ax1, ay1), fill=(214, 233, 245))
    d.rectangle((ax0, 218, ax1, ay1), fill=(120, 140, 160))  # street
    for sx, sw, sh in [(30, 34, 60), (72, 26, 84), (106, 40, 52), (154, 28, 76), (190, 36, 58), (234, 30, 88), (272, 38, 64)]:
        d.rectangle((sx, 218 - sh, sx + sw, 218), fill=(70, 90, 120))
    # balloon: big ellipse + basket (art shapes, no text over them)
    bal = (70, 118, 270, 200)
    d.ellipse(bal, fill=RED, outline=(120, 10, 10), width=2)
    d.ellipse((120, 128, 220, 190), fill=(200, 60, 60))
    d.polygon([(150, 200), (190, 200), (180, 224), (160, 224)], fill=(90, 60, 20))
    d.line((70, 160, 270, 160), fill=(120, 10, 10), width=2)
    reg_art((ax0, ay0, ax1, ay1), "hero1-art")
    # text zone (336..1000)
    tz = (336, 108, 1000, 260)
    draw_para(d, 336, 108, HERO1["kicker"], fnt(11, True), RED, h1, 660, label="h1-kicker")
    draw_para(d, 336, 126, HERO1["title"], fnt(22, True), NAVY, h1, 660, label="h1-title")
    draw_para(d, 336, 156, HERO1["deck"], fnt(12), INK, h1, 660, label="h1-deck")
    draw_para(d, 336, 196, HERO1["why"], fnt(11, True), TEAL, h1, 660, label="h1-why")
    bx = 336
    for i, b in enumerate(HERO1["badges"]):
        box = chip(d, bx, 228, b, fnt(11, True), NAVY, (255, 255, 255), h1, "h1-badge%d" % i)
        bx = box[2] + 10

    # ===== HERO 2 (12..500, 276..424) =====
    h2 = (12, 276, 500, 424)
    reg_panel(h2, "hero2")
    d.rectangle(h2, fill=PAPER, outline=NAVY, width=2)
    ax0, ay0, ax1, ay1 = 24, 288, 150, 412
    d.rectangle((ax0, ay0, ax1, ay1), fill=(250, 220, 200))
    d.polygon([(30, 330), (145, 330), (135, 372), (40, 372)], fill=(40, 40, 50))  # tanker hull
    d.rectangle((60, 306, 110, 330), fill=(60, 60, 70))
    d.polygon([(55, 306), (70, 282), (85, 306)], fill=(230, 120, 20))  # flame
    d.polygon([(95, 306), (108, 286), (121, 306)], fill=(240, 180, 40))
    for cx, cy in [(38, 396), (80, 402), (128, 394)]:
        d.ellipse((cx - 6, cy - 6, cx + 6, cy + 6), fill=(30, 30, 40))
        d.line((cx - 9, cy, cx + 9, cy), fill=(30, 30, 40), width=1)
        d.line((cx, cy - 9, cx, cy + 9), fill=(30, 30, 40), width=1)
    reg_art((ax0, ay0, ax1, ay1), "hero2-art")
    draw_para(d, 162, 286, HERO2["kicker"], fnt(10, True), RED, h2, 326, label="h2-kicker")
    draw_para(d, 162, 304, HERO2["title"], fnt(16, True), NAVY, h2, 326, label="h2-title")
    draw_para(d, 162, 344, HERO2["deck"], fnt(11), INK, h2, 326, label="h2-deck")
    draw_para(d, 162, 384, HERO2["why"], fnt(10, True), TEAL, h2, 326, label="h2-why")
    bx = 162
    for i, b in enumerate(HERO2["badges"]):
        box = chip(d, bx, 404, b, fnt(10, True), RED, (255, 255, 255), h2, "h2-badge%d" % i)
        bx = box[2] + 8

    # ===== HERO 3 (524..1012, 276..424) =====
    h3 = (524, 276, 1012, 424)
    reg_panel(h3, "hero3")
    d.rectangle(h3, fill=PAPER, outline=NAVY, width=2)
    ax0, ay0, ax1, ay1 = 536, 288, 660, 412
    d.rectangle((ax0, ay0, ax1, ay1), fill=(222, 238, 222))
    bars = [34, 52, 44, 74, 96]
    for i, bh in enumerate(bars):
        bx0 = 544 + i * 24
        d.rectangle((bx0, 400 - bh, bx0 + 16, 400), fill=TEAL if i < 4 else GOLD)
    d.line((540, 400, 656, 400), fill=INK, width=2)
    d.line([(552, 366), (576, 348), (600, 356), (624, 330), (648, 304)], fill=RED, width=3)
    reg_art((ax0, ay0, ax1, ay1), "hero3-art")
    draw_para(d, 672, 286, HERO3["kicker"], fnt(10, True), RED, h3, 328, label="h3-kicker")
    draw_para(d, 672, 304, HERO3["title"], fnt(16, True), NAVY, h3, 328, label="h3-title")
    draw_para(d, 672, 344, HERO3["deck"], fnt(11), INK, h3, 328, label="h3-deck")
    draw_para(d, 672, 384, HERO3["why"], fnt(10, True), TEAL, h3, 328, label="h3-why")
    bx = 672
    for i, b in enumerate(HERO3["badges"]):
        box = chip(d, bx, 404, b, fnt(10, True), NAVY, (255, 255, 255), h3, "h3-badge%d" % i)
        bx = box[2] + 8

    # ===== 10 cards: 5 cols x 2 rows (428..612) =====
    col_x = [12, 213, 414, 615, 816]
    col_w = [193, 193, 193, 193, 196]
    rows = [(428, 518), (526, 616)]
    for idx, (tag, region, place, title, deck, stat) in enumerate(CARDS):
        r, c = divmod(idx, 5)
        x0, y0 = col_x[c], rows[r][0]
        x1, y1 = x0 + col_w[c], rows[r][1]
        panel = (x0, y0, x1, y1)
        reg_panel(panel, "card%d" % idx)
        d.rectangle(panel, fill=PAPER, outline=LINE, width=1)
        d.rectangle((x0, y0, x1, y0 + 3), fill=NAVY)
        # tag chip (art) + region text beside it
        ftag = fnt(9, True)
        tw = int(ftag.getlength(tag))
        cbox = (x0 + 6, y0 + 8, x0 + 6 + tw + 10, y0 + 8 + 17)
        d.rounded_rectangle(cbox, radius=3, fill=RED if tag == "[C]" else (TEAL if tag == "[R]" else NAVY))
        reg_art(cbox, "card%d-tag" % idx)
        bb = d.textbbox((x0 + 11, y0 + 11), tag, font=ftag)
        d.text((x0 + 11, y0 + 11), tag, font=ftag, fill=(255, 255, 255))
        reg_text(bb, "card%d-tagtext" % idx, allow="card%d-tag" % idx)
        ALL_TEXT.append(tag)
        draw_para(d, cbox[2] + 6, y0 + 10, region, fnt(9, True), MUTED, panel, x1 - cbox[2] - 12, label="card%d-region" % idx)
        draw_para(d, x0 + 6, y0 + 30, place + " — " + title, fnt(11, True), NAVY, panel, x1 - x0 - 12, leading=12, label="card%d-title" % idx)
        draw_para(d, x0 + 6, y0 + 56, deck, fnt(9), INK, panel, x1 - x0 - 12, leading=10, label="card%d-deck" % idx)
        draw_para(d, x0 + 6, y1 - 13, stat, fnt(9, True), RED, panel, x1 - x0 - 12, leading=11, label="card%d-stat" % idx)

    # ===== MAP panel (12..330, 620..906) — land on its own layer =====
    mp = (12, 620, 330, 906)
    reg_panel(mp, "map")
    d.rectangle(mp, fill=PAPER, outline=NAVY, width=2)
    draw_para(d, 20, 626, "WORLD MAP — 8 HOTSPOTS", fnt(12, True), NAVY, mp, 300, label="map-title")
    layer = Image.new("RGB", (318, 286), OCEAN)
    ld = ImageDraw.Draw(layer)
    for poly in LAND_POLYS:
        ld.polygon(poly, fill=LAND)
        reg_art((12 + min(p[0] for p in poly), 620 + min(p[1] for p in poly),
                 12 + max(p[0] for p in poly), 620 + max(p[1] for p in poly)),
                "map-land")
    # pin pixel check: centre of EVERY pin must sit on drawn land (layer pixels)
    for num, px, py, _leg in PINS:
        got = layer.getpixel((px, py))
        assert got == LAND, "pin %d at (%d,%d) is not on land: %s" % (num, px, py, got)
    img.paste(layer, (12, 620))
    # pins: circle + centred number (number text allowed over its own pin art)
    for num, px, py, _leg in PINS:
        cx, cy = 12 + px, 620 + py
        r = 9
        assert cx - r >= mp[0] + 2 and cy - r >= mp[1] + 2 and cx + r <= mp[2] - 2 and cy + r <= mp[3] - 2, \
            "pin %d circle outside panel" % num
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=RED, outline=(255, 255, 255), width=2)
        reg_art((cx - r, cy - r, cx + r, cy + r), "pin%d" % num)
        nf = fnt(9, True)
        s = str(num)
        tw = int(nf.getlength(s))
        bb = d.textbbox((cx - tw // 2, cy - 6), s, font=nf)
        d.text((cx - tw // 2, cy - 6), s, font=nf, fill=(255, 255, 255))
        reg_text(bb, "pin%d-num" % num, allow="pin%d" % num)
    # legend: 2 cols x 4 rows, order must match pin numbering
    leg_f = fnt(9)
    for i, (num, _px, _py, leg) in enumerate(PINS):
        col, row = divmod(i, 4)
        lx = 20 + col * 158
        ly = 620 + 246 + row * 9
        txt = "%d %s" % (num, leg)
        ALL_TEXT.append(txt)
        bb = d.textbbox((lx, ly), txt, font=leg_f)
        assert bb[2] <= mp[2] - 2 and bb[3] <= mp[3] - 2, "legend outside map panel: %r" % txt
        d.text((lx, ly), txt, font=leg_f, fill=INK)
        reg_text(bb, "legend%d" % num)

    # ===== ALSO panel (342..1012, 620..906): 37 items, 3 cols, font 9 =====
    ap = (342, 620, 1012, 906)
    reg_panel(ap, "also")
    d.rectangle(ap, fill=PAPER, outline=NAVY, width=2)
    draw_para(d, 352, 624, "ALSO TODAY — 37 MORE STORIES", fnt(12, True), NAVY, ap, 650, label="also-title")
    also_f = fnt(9)
    assert also_f.size >= 9, "ALSO font below 9px"
    cols = [352, 574, 796]
    col_items = [ALSO[0:13], ALSO[13:25], ALSO[25:37]]
    for ci, items in enumerate(col_items):
        yy = 620 + 24
        for tag, text in items:
            full = tag + " " + text
            lines = wrap(full, also_f, 214)
            assert len(lines) <= 2, "ALSO item wraps to %d lines: %r" % (len(lines), full)
            ly = yy
            for ln in lines:
                bb = d.textbbox((cols[ci], ly), ln, font=also_f)
                assert bb[0] >= ap[0] + 2 and bb[1] >= ap[1] + 2 and bb[2] <= ap[2] - 2 and bb[3] <= ap[3] - 2, \
                    "ALSO text outside panel: %r" % ln
                d.text((cols[ci], ly), ln, font=also_f, fill=INK)
                reg_text(bb, "also:" + ln)
                ly += 10
            ALL_TEXT.append(full)
            yy += 20
        assert yy <= 620 + 24 + 13 * 20 + 2, "ALSO column overflow"

    # ===== footer / DATE CHECK (910..1018) =====
    fp = (12, 910, 1012, 1018)
    reg_panel(fp, "footer")
    d.rectangle(fp, fill=NAVY)
    draw_para(d, 20, 916, DATE_CHECK[0], fnt(10, True), GOLD, fp, 984, label="datecheck-1")
    draw_para(d, 20, 934, DATE_CHECK[1], fnt(10, True), GOLD, fp, 984, label="datecheck-2")
    draw_para(d, 20, 956, REGIONS, fnt(10), (220, 228, 240), fp, 984, label="regions")
    draw_para(d, 20, 976, "Sources: Reuters · AP · BBC · CNN · NPR · UKMTO · ONS · FCC — All stories verified 26 Nov 2026. 50 stories: 3 heroes + 10 cards + 37 also.",
              fnt(9), (180, 190, 205), fp, 984, label="sources")
    ALL_TEXT.append(DATE_CHECK[0])
    ALL_TEXT.append(DATE_CHECK[1])
    ALL_TEXT.append(REGIONS)

    # ===== global asserts =====
    for (ax0, ay0, ax1, ay1, al) in ART:
        for (tx0, ty0, tx1, ty1, tl, allow) in TEXT:
            if allow == al:
                continue
            if tl.startswith("pin") and al == "map-land":
                continue  # pin numbers sit on drawn land by design (pixel-checked)
            assert not (ax0 < tx1 and ax1 > tx0 and ay0 < ty1 and ay1 > ty0), \
                "art-vs-text overlap: %s vs %s" % (al, tl)
    full = " ".join(ALL_TEXT)
    also_text = " ".join(t + " " + s for t, s in ALSO)
    for banned in ["60 mph", "$93.8", "2M", "14 partners", "20% China", "+1.6%"]:
        assert banned not in also_text, "hero stat repeated in ALSO: %s" % banned
    # banned-date stories must NEVER appear as ALSO stories (DATE CHECK only)
    for banned in ["Shenzhou", "Cartagena", "Australia", "energy cap", "Huawei"]:
        assert banned not in also_text, "banned phrase in ALSO: %s" % banned
    # DATE CHECK must hold exactly the seven banned-date items, nothing else
    _dc = " ".join(DATE_CHECK)
    for _p in ["COP31 failed (22 Nov)", "Shenzhou-24 launch (25 Nov)",
               "Cairo tanker, 31 killed (25 Nov)", "Cartagena hostages freed (25 Nov)",
               "Australia-Solomon pact (25 Nov)", "UK energy +26% (25 Nov)",
               "Huawei convicted (24 Nov)"]:
        assert _p in _dc, "DATE CHECK missing: %s" % _p
    assert "tariffs announced" not in _dc, "tariffs announced in DATE CHECK"
    assert "186" not in full and "161" not in full and "720" not in full, "stale 22 Nov numbers present"
    assert "Bangchak" not in full, "Bangchak word present"
    assert "third senior Hamas official" not in full.lower(), "banned phrase present"
    assert full.count("Ras Tanura") == 1, "Ras Tanura count %d" % full.count("Ras Tanura")
    assert full.count("Philadelphia") == 1, "Philadelphia count %d" % full.count("Philadelphia")
    assert 'grandmaster of politics' in full, "Kushner quote missing"
    assert "Kryvyi Rih" in full, "Kryvyi Rih missing"
    for tag, text in ALSO:
        if "25 Nov" in text:
            assert tag == "[CL]", "25 Nov ALSO item without [CL]: %r" % text
    assert len(REGIONS.split("·")) == 10, "regions must be 10"

    img.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    assert img.size == (1024, 1024), "size %s" % (img.size,)
    assert size <= 1024 * 1024, "entry.png %d bytes > 1 MiB" % size
    print("OK entry.png %d bytes %s" % (size, img.size))


if __name__ == "__main__":
    main()
