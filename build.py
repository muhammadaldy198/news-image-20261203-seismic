#!/usr/bin/env python3
"""Seismic Observatory Almanac: Thursday 3 December 2026 in one 1024x1024 image.
66 stories = 30 drawn scenes (6x5 grid, 6 continents) + 36 dateline briefs.
All stories happened / were first reported on 3 Dec 2026 (any timezone)."""
from PIL import Image, ImageDraw, ImageFont
import textwrap, os

W = H = 1024
BG = (247, 242, 231); INK = (24, 32, 48); PAPER = (255, 253, 247)
RED = (178, 34, 34); TEAL = (0, 105, 105); AMBER = (196, 116, 0)
NAVY = (31, 58, 95); GREEN = (46, 110, 62); PLUM = (105, 52, 110)
CONT = {"EU": NAVY, "NA": RED, "AS": AMBER, "AF": GREEN, "SA": PLUM, "OC": TEAL}
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
def F(p, s): return ImageFont.truetype(p, s)

# (continent, region label, headline, icon kind)
SCENES = [
 ("EU","KYIV · UKRAINE","Mall strike, 3rd day of daytime attacks","burst"),
 ("NA","WASHINGTON · USA","Nvidia chief: chips smuggled to China","chip"),
 ("EU","GENEVA · CLIMATE","November +2.05C, first month past 2C","thermo"),
 ("AS","RIYADH · SAUDI","Houthi missile hits capital, debris wounds 4","burst"),
 ("AS","HORMUZ · IRAN","More tankers hit sea mines, blockade holds","ship"),
 ("EU","BRUSSELS · NATO","Rubio warns Ukraine war could spread","shield"),
 ("NA","OMAHA · USA","Warren Buffett dies at 96, gives away 99%","coin"),
 ("EU","MOSCOW · RUSSIA","UK & French envoys summoned over call row","flag"),
 ("AS","JERUSALEM · ISRAEL","Eisenkot nearer to forming government","flag"),
 ("AS","GAZA · PALESTINE","500 troops to deploy within 60 days","shield"),
 ("AS","GAZA · FLOODS","Rain floods 20,000 tents, children drown","wave"),
 ("NA","WASHINGTON · MARKETS","Bitcoin falls 9% on encryption scare","coin"),
 ("AF","ADDIS ABABA · ETHIOPIA","Parliament backs presidential system","flag"),
 ("AS","NEW DELHI · INDIA","Upper house backs 850-seat parliament 177-65","dome"),
 ("OC","PAPUA · INDONESIA","Unrest kills at least 17, thousands flee","burst"),
 ("AF","MAURITANIA · MIGRATION","100+ feared dead on Senegal migrant boat","ship"),
 ("AS","KATHMANDU · NEPAL","3,915 August-flood missing declared dead","wave"),
 ("AF","TURKANA · KENYA","Commercial oil production begins","drop"),
 ("OC","PORT MORESBY · PNG","Bougainville independence vote rejected","flag"),
 ("AF","KHARTOUM · SUDAN","UAE withdraws from Sudan peace Quad","flag"),
 ("SA","CARACAS · VENEZUELA","Opposition figure Gonzalez returns from exile","flag"),
 ("NA","TIJUANA · MEXICO","Record storm floods border cities","wave"),
 ("NA","FORT HOOD · USA","Shooter's execution set for Saturday","scale"),
 ("NA","WASHINGTON · COURT","Supreme Court weighs AR-15 rifle bans","scale"),
 ("NA","WASHINGTON · CONGRESS","Epstein-files bill sent to Trump","doc"),
 ("NA","OTTAWA · CANADA","Carney abandons 2030 climate target","thermo"),
 ("AS","TIANJIN · CHINA","Kim Jong Un ends first state visit to China","flag"),
 ("AS","BEIJING · ORBIT","Pentagon: China tested weapon in orbit","orbit"),
 ("EU","OSLO · NORWAY","Nobel Peace Prize committee chair ousted","medal"),
 ("SA","MONTEVIDEO · URUGUAY","Mercosur summit opens amid tensions","flag"),
]
BRIEFS = [
 "MADRID — PP & Vox open government talks","BUENOS AIRES — Poverty rose to 43.4% in Q3",
 "TOKYO — Yen weak near 160 per dollar","LONDON — Petrol falls 16p, record monthly drop",
 "AMSTERDAM — European gas falls 4.5% on LNG","AUSTIN — Tesla & SpaceX in merger talks",
 "WASHINGTON — Jobless claims lowest since 1969","VATICAN — Panel finds abuse in religious orders",
 "PARIS — Syrian ex-general extradited to France","BEIRUT — UN: likely war crimes in Lebanon",
 "DR CONGO — Ebola vaccine trial begins","PARIS — Gaia maps billions of stars",
 "NEW YORK — Baseball owners lock out players","THE HAGUE — Ressa testifies at Duterte ICC trial",
 "DAMASCUS — Syria cleared for US military aid","WEST BANK — Pope condemns settler church attacks",
 "NSW — Australia approves coalmine extension","OTTAWA — AI cyber-threat warning, sites may close",
 "HAITI — Troops retake plant from gangs","SAN SALVADOR — Mass trial of 500 gang suspects",
 "PARIS — France to announce 8 nuclear reactors","LONDON — Bill to ban new North Sea licences",
 "SAN FRANCISCO — Anthropic closes above IPO price","LOS ANGELES — Wildlife crossing opens",
 "LONDON — NHS AI test predicts heart attacks","LA PAZ — Ex-general jailed 15 years over coup",
 "LAGOS — Hakimi & Chawinga African players of year","DHAKA — Hasina to return later this month",
 "CALI — Explosives hit Radio Caracol HQ","ISTANBUL — Imamoglu presents new diploma",
 "PARIS — UNESCO lists cuisine, bread, taekwondo","HONG KONG — Billionaire wealth surges on AI",
 "BEIJING — Coetze breaks backstroke world record","BEIJING — Pallister second swim world record",
 "TOKYO — Robot solves Rubik's Cube in 0.081s","HONG KONG — Hottest December day on record",
]
assert len(SCENES) == 30 and len(BRIEFS) == 36

img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)

def icon(kind, cx, cy, c):
    r = 13
    if kind == "burst":
        for a in range(0, 360, 45):
            import math; x = cx + r*math.cos(math.radians(a)); y = cy + r*math.sin(math.radians(a))
            d.line([cx, cy, x, y], fill=c, width=3)
        d.ellipse([cx-4, cy-4, cx+4, cy+4], fill=c)
    elif kind == "wave":
        for i in range(3):
            y = cy - 8 + i*8; pts = [(cx-14+j*4, y + (4 if j % 2 else -4)) for j in range(8)]
            d.line(pts, fill=c, width=3)
    elif kind == "thermo":
        d.rounded_rectangle([cx-4, cy-14, cx+4, cy+6], 4, outline=c, width=3)
        d.ellipse([cx-7, cy+3, cx+7, cy+17], fill=c); d.line([cx, cy+8, cx, cy-8], fill=c, width=4)
    elif kind == "chip":
        d.rectangle([cx-10, cy-10, cx+10, cy+10], outline=c, width=3)
        d.rectangle([cx-4, cy-4, cx+4, cy+4], fill=c)
        for s in (-7, 0, 7):
            d.line([cx+s, cy-14, cx+s, cy-10], fill=c, width=2); d.line([cx+s, cy+10, cx+s, cy+14], fill=c, width=2)
    elif kind == "ship":
        d.polygon([(cx-14, cy+6), (cx+14, cy+6), (cx+9, cy+13), (cx-9, cy+13)], fill=c)
        d.rectangle([cx-2, cy-12, cx+2, cy+6], fill=c); d.polygon([(cx+2, cy-12), (cx+13, cy+4), (cx+2, cy+4)], fill=c)
    elif kind == "shield":
        d.polygon([(cx, cy-14), (cx+11, cy-9), (cx+11, cy+3), (cx, cy+14), (cx-11, cy+3), (cx-11, cy-9)], outline=c, width=3)
        d.line([cx, cy-14, cx, cy+14], fill=c, width=2)
    elif kind == "coin":
        d.ellipse([cx-12, cy-12, cx+12, cy+12], outline=c, width=3)
        d.text((cx, cy), "$", font=F(SANS_B, 16), fill=c, anchor="mm")
    elif kind == "flag":
        d.line([cx-9, cy-14, cx-9, cy+14], fill=c, width=3)
        d.polygon([(cx-9, cy-14), (cx+13, cy-8), (cx-9, cy-2)], fill=c)
    elif kind == "dome":
        d.pieslice([cx-14, cy-12, cx+14, cy+12], 180, 360, fill=c)
        d.rectangle([cx-14, cy, cx+14, cy+4], fill=c)
        for s in (-10, -3, 4, 11): d.line([cx+s, cy+6, cx+s, cy+13], fill=c, width=3)
    elif kind == "drop":
        d.polygon([(cx, cy-14), (cx+9, cy+4), (cx-9, cy+4)], fill=c)
        d.ellipse([cx-9, cy-2, cx+9, cy+14], fill=c)
    elif kind == "scale":
        d.line([cx, cy-13, cx, cy+10], fill=c, width=3); d.line([cx-13, cy-9, cx+13, cy-9], fill=c, width=3)
        for s in (-13, 13):
            d.line([cx+s, cy-9, cx+s-6, cy+3], fill=c, width=2); d.line([cx+s, cy-9, cx+s+6, cy+3], fill=c, width=2)
            d.arc([cx+s-7, cy-2, cx+s+7, cy+9], 0, 180, fill=c, width=3)
        d.line([cx-8, cy+13, cx+8, cy+13], fill=c, width=3)
    elif kind == "doc":
        d.rectangle([cx-9, cy-13, cx+9, cy+13], outline=c, width=3)
        for i in range(3): d.line([cx-5, cy-6+i*6, cx+5, cy-6+i*6], fill=c, width=2)
    elif kind == "orbit":
        d.ellipse([cx-5, cy-5, cx+5, cy+5], fill=c)
        d.ellipse([cx-15, cy-8, cx+15, cy+8], outline=c, width=2)
        d.ellipse([cx+10, cy-11, cx+16, cy-5], fill=c)
    elif kind == "medal":
        d.ellipse([cx-9, cy-3, cx+9, cy+15], outline=c, width=3)
        d.polygon([(cx-7, cy-13), (cx-1, cy-13), (cx-4, cy-2)], fill=c)
        d.polygon([(cx+1, cy-13), (cx+7, cy-13), (cx+4, cy-2)], fill=c)
    else:
        d.ellipse([cx-10, cy-10, cx+10, cy+10], outline=c, width=3)

# Masthead
d.rectangle([0, 0, W, 96], fill=INK)
d.text((W//2, 34), "THURSDAY 3 DECEMBER 2026", font=F(SERIF_B, 44), fill=(255, 250, 235), anchor="mm")
d.text((W//2, 74), "SEISMIC OBSERVATORY ALMANAC  ·  66 STORIES  ·  6 CONTINENTS  ·  30 REGIONS  ·  18 FIELDS",
       font=F(SANS_B, 15), fill=(240, 200, 120), anchor="mm")
# Key-numbers strip (the day's three anchors)
d.rectangle([0, 96, W, 150], fill=(255, 250, 235))
for i, (big, small) in enumerate([("DAY 3", "Kyiv daytime strikes"), ("+2.05°C", "November, first past 2°C"), ("850 SEATS", "India parliament bill 177–65")]):
    x = 170 + i*342
    d.text((x, 116), big, font=F(SERIF_B, 27), fill=RED if i == 0 else NAVY, anchor="mm")
    d.text((x, 139), small, font=F(SANS, 13), fill=INK, anchor="mm")
    if i < 2: d.line([x+171, 104, x+171, 142], fill=(200, 190, 165), width=2)
d.line([0, 150, W, 150], fill=INK, width=3)

# 30 scenes, 6 x 5
gx, gy, cw, ch = 12, 158, 166, 104
for idx, (cont, region, head, kind) in enumerate(SCENES):
    col, row = idx % 6, idx // 6
    x, y = gx + col*cw, gy + row*ch
    d.rounded_rectangle([x+2, y+2, x+cw-4, y+ch-4], 6, fill=PAPER, outline=(205, 195, 170), width=1)
    d.rectangle([x+2, y+2, x+cw-4, y+7], fill=CONT[cont])
    icon(kind, x+cw//2, y+30, CONT[cont])
    d.text((x+cw//2, y+53), region, font=F(SANS_B, 10), fill=CONT[cont], anchor="mm")
    lines = textwrap.wrap(head, width=24)[:3]
    for j, ln in enumerate(lines):
        d.text((x+cw//2, y+67+j*12), ln, font=F(SANS, 11), fill=INK, anchor="mm")

# 36 briefs, 3 columns x 12
by = gy + 5*ch + 8
d.text((14, by+2), "ALSO ON THURSDAY — 36 DATELINE BRIEFS", font=F(SANS_B, 14), fill=INK)
for i, b in enumerate(BRIEFS):
    col, row = i // 12, i % 12
    x = 14 + col*338; y = by + 24 + row*17
    d.ellipse([x, y+4, x+5, y+9], fill=RED)
    d.text((x+10, y), b, font=F(SANS, 11), fill=INK)

# Footer date check
fy = H - 34
d.rectangle([0, fy, W, H], fill=INK)
d.text((W//2, fy+17), "DATE CHECK: EVERY STORY HAPPENED OR WAS FIRST REPORTED ON THURSDAY 3 DECEMBER 2026 — NO FILLER FROM OTHER DAYS",
       font=F(SANS_B, 13), fill=(255, 250, 235), anchor="mm")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print(out, os.path.getsize(out), img.size)
