#!/usr/bin/env python3
"""Sofa Fluff Denial — editorial-cartoon golden retriever, drawn with PIL.
King of Fluff: proud chest-out pose, fluff crown + beard, side-eye whistling,
one paw raised, exploded sofa behind, speech bubble denial."""
import math, os, random
from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample, downscale at end
W = 1024 * S
img = Image.new("RGB", (W, W), (246, 231, 205))
d = ImageDraw.Draw(img, "RGBA")
rng = random.Random(48346)

def sc(v): return v * S
def box(x0, y0, x1, y1): return [sc(x0), sc(y0), sc(x1), sc(y1)]
def E(x0, y0, x1, y1, **k): d.ellipse(box(x0, y0, x1, y1), **k)
def RR(x0, y0, x1, y1, r, **k): d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(r), **k)
def P(pts, **k): d.polygon([(sc(x), sc(y)) for x, y in pts], **k)
def L(pts, fill, w=5, joint="curve"):
    d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=sc(w), joint=joint)
def ARC(x0, y0, x1, y1, a0, a1, fill, w=5): d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill, width=sc(w))
def font(size, bold=True):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    try: return ImageFont.truetype(p, sc(size))
    except Exception: return ImageFont.load_default()
def rot_ellipse(cx, cy, w, h, angle, fill, outline=None, ow=5):
    layer = Image.new("RGBA", (sc(w)+sc(20), sc(h)+sc(20)), (0,0,0,0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse([sc(10), sc(10), sc(w)+sc(10), sc(h)+sc(10)], fill=fill,
               outline=outline, width=sc(ow) if outline else 1)
    layer = layer.rotate(angle, expand=True, resample=Image.BICUBIC)
    img.paste(layer, (int(sc(cx)-layer.width/2), int(sc(cy)-layer.height/2)), layer)

INK = (74, 44, 28)
GOLD = (232, 164, 76); GOLD_D = (196, 122, 44); GOLD_L = (250, 205, 130)
CREAM = (255, 243, 214); FLUFF = (255, 250, 238); FLUFF_S = (232, 214, 182)
TEAL = (38, 128, 128); TEAL_D = (24, 92, 98); TEAL_L = (72, 160, 156)

def fluff(cx, cy, r, n=14, seed=1):
    r_ = random.Random(seed)
    for i in range(n):
        a = r_.uniform(0, 6.283); dist = r_.uniform(0, r*0.62)
        x, y = cx + math.cos(a)*dist, cy + math.sin(a)*dist*0.72
        rr = r * r_.uniform(0.34, 0.58)
        E(x-rr, y-rr*0.82, x+rr, y+rr*0.82, fill=FLUFF, outline=FLUFF_S, width=sc(3))
    E(cx-r*0.42, cy-r*0.34, cx+r*0.42, cy+r*0.34, fill=(255,255,250))

# ---------- room ----------
for i in range(64):  # wall gradient
    t = i/63
    c = tuple(int(a+(b-a)*t) for a, b in zip((252,238,210),(240,205,160)))
    d.rectangle([0, sc(i*11), W, sc(i*11+12)], fill=c)
d.rectangle(box(0, 700, 1024, 1024), fill=(168, 108, 66))          # floor
for x in range(-200, 1200, 150):
    L([(x, 1024), (x+260, 700)], (140, 86, 50), 4)
L([(0,700),(1024,700)], (120,72,40), 6)
E(60, 800, 964, 1005, fill=(178, 62, 58), outline=(140,44,44), width=sc(6))  # rug
E(120, 830, 904, 980, fill=(196, 82, 72), outline=(226,170,120), width=sc(4))
# window light left
RR(52, 60, 262, 330, 14, fill=(196, 228, 235), outline=(150,104,64), width=sc(10))
L([(157,60),(157,330)], (150,104,64), 8); L([(52,195),(262,195)], (150,104,64), 8)
E(78, 82, 150, 150, fill=(255, 224, 120))
P([(262,330),(520,700),(180,700),(60,360)], fill=(255,240,190,70))

# ---------- sofa ----------
RR(78, 318, 946, 700, 46, fill=TEAL_D, outline=INK, width=sc(6))
RR(108, 342, 492, 590, 36, fill=TEAL, outline=TEAL_D, width=sc(5))   # left back cushion intact
RR(516, 342, 916, 590, 36, fill=TEAL, outline=TEAL_D, width=sc(5))   # right back cushion
# exploded hole in right cushion
hole = [(712,372),(812,348),(890,396),(916,478),(878,556),(776,578),(706,532),(682,452)]
P(hole, fill=(52, 38, 30), outline=INK)
for i in range(9):  # torn flaps
    a = i/8*6.283; cx, cy = 800+math.cos(a)*112, 462+math.sin(a)*102
    tx, ty = 800+math.cos(a)*158, 462+math.sin(a)*140
    px, py = -math.sin(a)*26, math.cos(a)*26
    P([(cx-px,cy-py),(cx+px,cy+py),(tx,ty)], fill=TEAL_L if i%2 else TEAL, outline=TEAL_D)
fluff(800, 462, 122, 24, seed=7); fluff(724, 398, 64, 12, seed=8); fluff(878, 528, 68, 12, seed=9); fluff(800, 356, 58, 12, seed=10)
for sx, sy in [(762,448),(836,486)]:  # springs popping out
    pts = [(sx + (18 if i%2 else -18), sy - i*13) for i in range(7)]
    L(pts, (90,90,100), 6)
    E(pts[-1][0]-13, pts[-1][1]-16, pts[-1][0]+13, pts[-1][1]+10, fill=FLUFF, outline=FLUFF_S, width=sc(3))
RR(66, 500, 196, 716, 42, fill=TEAL, outline=INK, width=sc(6))       # arms
RR(828, 500, 958, 716, 42, fill=TEAL, outline=INK, width=sc(6))
RR(150, 596, 512, 700, 28, fill=TEAL_L, outline=TEAL_D, width=sc(5)) # seat cushions
RR(512, 596, 874, 700, 28, fill=TEAL_L, outline=TEAL_D, width=sc(5))
for x in (150, 850): RR(x, 700, x+34, 748, 8, fill=(90,54,32), outline=INK, width=sc(4))
fluff(300, 620, 56, 12, seed=11); fluff(880, 640, 60, 12, seed=12)

# airborne fluff + motion arcs
for i, (x, y, r) in enumerate([(250,300,34),(830,300,40),(920,420,30),(150,470,36),
                               (620,250,28),(380,180,26),(90,620,34),(950,700,36)]):
    fluff(x, y, r, 10, seed=20+i)
    ARC(x-r-16, y-r, x+r+16, y+r, 200, 320, (190,150,105), 4)

# ---------- dog (center, proud) ----------
# tail wagging right
L([(640,830),(760,800),(812,712)], GOLD_D, 44); L([(640,830),(760,800),(812,712)], GOLD, 30)
for i, r in enumerate((58, 84, 110)):
    ARC(760-r, 700-r, 760+r, 700+r, -55, 35, (190,130,70), 6)
# haunches + body
E(300, 640, 724, 940, fill=GOLD, outline=INK, width=sc(6))
P([(392,520),(632,520),(690,880),(334,880)], fill=GOLD, outline=INK)
E(392, 500, 632, 900, fill=GOLD)
# chest cream scalloped fur
for i in range(8):
    y=560+i*42; wdt=86-abs(i-3)*8
    E(512-wdt, y, 512+wdt, y+92, fill=CREAM)
E(452,540,572,640,fill=CREAM)
# fluff rosette medal on chest (proud award)
for a in range(0,360,45):
    x,y=512+math.cos(math.radians(a))*34,700+math.sin(math.radians(a))*34
    E(x-24,y-24,x+24,y+24,fill=FLUFF,outline=FLUFF_S,width=sc(3))
E(482,670,542,730,fill=(214,64,64),outline=INK,width=sc(4))
d.text((sc(512),sc(700)),"1",font=font(36),fill=(255,255,255),anchor="mm")
P([(496,726),(512,726),(504,792)],fill=(178,62,58),outline=INK)
P([(512,726),(528,726),(520,792)],fill=(214,64,64),outline=INK)
# hind paws
for cx in (338, 686):
    E(cx-72, 862, cx+72, 942, fill=GOLD_L, outline=INK, width=sc(6))
    for dx in (-30, 0, 30): L([(cx+dx, 896), (cx+dx, 926)], INK, 5)
# left front leg straight (proud statue)
RR(382, 686, 462, 906, 32, fill=GOLD, outline=INK, width=sc(6))
E(368, 868, 478, 940, fill=GOLD_L, outline=INK, width=sc(6))
for dx in (-26, 2, 30): L([(423+dx, 900), (423+dx, 928)], INK, 5)
# right front leg raised — "who, me?" shrug paw
L([(600,712),(676,676),(700,592)], GOLD, 62)
E(668, 540, 776, 650, fill=GOLD_L, outline=INK, width=sc(6))   # raised paw pad toward viewer
E(698, 576, 746, 626, fill=(214,130,120), outline=INK, width=sc(4))
for dx, dy in [(-38,-6),(0,-22),(38,-6)]:
    E(722+dx-17, 566+dy-15, 722+dx+17, 566+dy+15, fill=(214,130,120), outline=INK, width=sc(3))
fluff(722, 538, 28, 9, seed=31)  # fluff stuck on raised paw

# ears (behind head sides)
rot_ellipse(330, 452, 150, 300, 22, GOLD_D, INK, 6)
rot_ellipse(694, 452, 150, 300, -22, GOLD_D, INK, 6)
rot_ellipse(340, 466, 84, 220, 22, (172,102,40))
rot_ellipse(684, 466, 84, 220, -22, (172,102,40))
# head
E(336, 196, 688, 556, fill=GOLD, outline=INK, width=sc(7))
E(400, 210, 624, 420, fill=(240,182,96))  # forehead light
# muzzle
E(408, 388, 616, 552, fill=CREAM, outline=INK, width=sc(5))
E(462, 382, 562, 452, fill=(58,38,34), outline=INK, width=sc(5))  # nose
E(482, 392, 522, 416, fill=(255,255,255,190))
L([(512,452),(512,486)], INK, 6)
E(528, 478, 570, 520, fill=(120,52,48), outline=INK, width=sc(5))  # whistling "o" mouth
E(540, 490, 558, 508, fill=(70,28,28))
ARC(420, 452, 512, 530, 25, 105, INK, 6)  # smug half-smile left
# eyes: side-glance up-left, innocent brows
for cx in (440, 584):
    E(cx-42, 316, cx+42, 392, fill=(255,255,255), outline=INK, width=sc(5))
    E(cx-40, 320, cx-2, 366, fill=(52,32,24))       # pupil pushed left/up
    E(cx-34, 326, cx-18, 342, fill=(255,255,255))
    ARC(cx-48, 282, cx+48, 340, 195, 345, INK, 9)    # raised brow
# rosy cheeks
E(372, 420, 438, 468, fill=(244,150,120,130)); E(586, 420, 652, 468, fill=(244,150,120,130))
# fluff crown + beard (the twist: wearing the evidence)
fluff(512, 196, 92, 20, seed=41); fluff(424, 226, 56, 12, seed=42); fluff(602, 226, 56, 12, seed=43)
fluff(392, 520, 54, 12, seed=44); fluff(634, 520, 54, 12, seed=45); fluff(512, 566, 58, 12, seed=46)
# sofa tag stuck to right ear
tag = Image.new("RGBA", (sc(96), sc(52)), (0,0,0,0)); td = ImageDraw.Draw(tag)
td.rounded_rectangle([0,0,sc(96),sc(52)], radius=sc(8), fill=(255,252,240), outline=INK, width=sc(4))
td.text((sc(48), sc(26)), "SOFA", font=font(26), fill=(178,62,58), anchor="mm")
tag = tag.rotate(24, expand=True, resample=Image.BICUBIC)
img.paste(tag, (sc(268), sc(540)), tag)
# musical notes (whistling innocence)
for x, y, s_ in [(218,452,42),(168,372,32),(238,316,26)]:
    E(x-s_*0.42, y, x+s_*0.42, y+s_*0.62, fill=(90,60,140))
    L([(x+s_*0.4,y+s_*0.1),(x+s_*0.4,y-s_)], (90,60,140), 7)
    P([(x+s_*0.4,y-s_),(x+s_*0.95,y-s_*0.72),(x+s_*0.4,y-s_*0.42)], fill=(90,60,140))

# ---------- fluff sea foreground ----------
for i, (x, y, r) in enumerate([(120,900,110),(280,950,120),(760,950,124),(910,895,108),
                               (512,992,104),(180,790,74),(852,786,78),(408,962,72),(624,966,74)]):
    fluff(x, y, r, 18, seed=60+i)
for i in range(26):  # stray tufts
    x, y = rng.uniform(40, 984), rng.uniform(640, 990)
    if 330 < x < 700 and y < 900: continue
    fluff(x, y, rng.uniform(16, 34), 8, seed=100+i)
# paw prints in fluff leading away from sofa
for x, y in [(820,760),(748,806),(842,842)]:
    E(x-16,y-12,x+16,y+14, fill=FLUFF_S)
    for dx in (-22,0,22): E(x+dx-8,y-30,x+dx+8,y-14, fill=FLUFF_S)

# torn cushion chunk on floor (left) with fluff spilling
P([(96,796),(252,756),(300,838),(214,902),(104,884)], fill=TEAL, outline=INK)
P([(150,800),(252,772),(276,830),(196,866)], fill=(52,38,30))
fluff(214, 822, 62, 14, seed=71); fluff(300, 866, 44, 10, seed=72)
for i,(x,y) in enumerate([(360,820),(430,848),(700,812),(776,760)]):
    fluff(x,y,30,9,seed=80+i)
# ---------- speech bubble ----------
RR(648, 66, 968, 216, 42, fill=(255,255,255), outline=INK, width=sc(7))
P([(700,206),(760,206),(646,330)], fill=(255,255,255))
L([(700,206),(646,330)], INK, 7); L([(760,206),(646,330)], INK, 7)
d.text((sc(808), sc(118)), "I was", font=font(58), fill=INK, anchor="mm")
d.text((sc(808), sc(178)), "napping.", font=font(58), fill=INK, anchor="mm")

out = img.resize((1024, 1024), Image.LANCZOS)
os.makedirs("/output", exist_ok=True)
out.save("/output/entry.png", optimize=True)
print("wrote /output/entry.png", out.size, os.path.getsize("/output/entry.png"))
