from PIL import Image, ImageDraw, ImageFont
import math

W = H = 1024
img = Image.new("RGB", (W, H), (24, 42, 58))
d = ImageDraw.Draw(img, "RGBA")
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(p, s): return ImageFont.truetype(p, s)
def rr(box, r, **kw): d.rounded_rectangle(box, radius=r, **kw)
def ell(box, **kw): d.ellipse(box, **kw)
def line(pts, **kw): d.line(pts, **kw)

# wall glow + desk
for i in range(28):
    r = 720 - i * 22
    ell([512-r, 430-r, 512+r, 430+r], fill=(38, 74, 92, 14))
d.rectangle([0, 760, 1024, 1024], fill=(94, 58, 40))
d.rectangle([0, 760, 1024, 782], fill=(126, 82, 52))

# monitor, upper right, tilted glow of gibberish
rr([548, 54, 992, 452], 26, fill=(16, 20, 30), outline=(8, 10, 16), width=8)
rr([574, 80, 966, 396], 14, fill=(13, 46, 58))
d.polygon([(574, 396), (760, 80), (900, 80), (700, 396)], fill=(255, 255, 255, 18))
gib = ["asdfghjkl;;;;", "qqqq wwww eeee", "zxcvbnm12345", ";;;;]]]]]]]]|"]
for i, s in enumerate(gib):
    d.text((596, 108 + i * 68), s, font=font(MONO, 40 if i != 1 else 36),
           fill=(140, 255, 190) if i % 2 == 0 else (220, 245, 255))
d.rectangle([596, 386 - 8, 622, 386], fill=(140, 255, 190))
# monitor stand
d.polygon([(735, 452), (805, 452), (835, 540), (705, 540)], fill=(20, 24, 34))
rr([650, 532, 890, 560], 12, fill=(20, 24, 34))

# keyboard: big trapezoid across the bottom
kb = [(36, 724), (988, 724), (1024, 1004), (0, 1004)]
d.polygon(kb, fill=(38, 42, 58), outline=(12, 14, 22))
# key rows in perspective
letters = ["QWERTYUIOP", "ASDFGHJKL;", "ZXCVBNM,./"]
for row in range(3):
    y0 = 748 + row * 72
    y1 = y0 + 56
    inset = 54 - row * 14
    kw = (1024 - inset * 2) / 10
    for col in range(10):
        x0 = inset + col * kw + 5
        x1 = inset + (col + 1) * kw - 5
        pressed = (row == 1 and col in (5, 6))
        rr([x0, y0 + (8 if pressed else 0), x1, y1],
           10, fill=(255, 196, 64) if pressed else (226, 232, 240),
           outline=(20, 24, 36), width=4)
        ch = letters[row][col]
        f = font(SANS, 30)
        tw = d.textlength(ch, font=f)
        d.text(((x0 + x1 - tw) / 2, y0 + 10 + (8 if pressed else 0)), ch,
               font=f, fill=(30, 34, 48))
# space bar
rr([300, 968, 724, 1000], 10, fill=(226, 232, 240), outline=(20, 24, 36), width=4)

# ---- cat (orange tabby), sitting on the keyboard, close-up ----
ORANGE = (244, 150, 52); DARK = (196, 96, 28); CREAM = (255, 238, 214)
OUT = (70, 36, 18)
# tail curling around the right side onto the keys
d.arc([560, 600, 900, 880], start=300, end=140, fill=ORANGE, width=64)
d.arc([560, 600, 900, 880], start=300, end=140, fill=OUT, width=4)
for a in (330, 0, 35, 75):
    x = 730 + 168 * math.cos(math.radians(a)); y = 740 + 138 * math.sin(math.radians(a))
    line([(x-16, y-20), (x+16, y+20)], fill=DARK, width=13)
# body
ell([196, 470, 660, 850], fill=ORANGE, outline=OUT, width=7)
ell([300, 560, 560, 845], fill=CREAM)
# haunches: low, wide, mostly behind the keyboard line
ell([150, 716, 372, 872], fill=ORANGE, outline=OUT, width=6)
ell([486, 716, 700, 872], fill=ORANGE, outline=OUT, width=6)
for x in (216, 262, 308):  # left hind toes peeking over the keys
    line([(x, 822), (x, 862)], fill=OUT, width=6)
# body stripes
for x in (250, 300, 560, 610):
    line([(x, 540), (x-14, 610)], fill=DARK, width=14)

# raised left paw: the "wasn't me" wave
line([(280, 640), (168, 520)], fill=ORANGE, width=76)
line([(280, 640), (168, 520)], fill=OUT, width=4)
ell([96, 430, 240, 574], fill=ORANGE, outline=OUT, width=7)
ell([138, 496, 198, 552], fill=(250, 160, 170))          # main pad
for cx, cy in ((122, 462), (162, 448), (202, 462)):
    ell([cx-17, cy-21, cx+17, cy+21], fill=(250, 160, 170))

# planted right leg + paw squarely on the glowing keys
line([(554, 612), (622, 800)], fill=ORANGE, width=92)
line([(510, 630), (578, 800)], fill=OUT, width=6)
line([(600, 626), (666, 796)], fill=OUT, width=6)
ell([508, 566, 602, 660], fill=ORANGE)  # rounded shoulder cap
ell([540, 764, 724, 862], fill=ORANGE, outline=OUT, width=7)
for cx in (584, 632, 680):  # toe beans pressing down
    ell([cx-21, 800, cx+21, 854], fill=ORANGE, outline=OUT, width=5)
# impact starbursts where the paw lands
for cx, cy, r in ((560, 768, 34), (712, 760, 28)):
    for k in range(6):
        a = math.radians(k * 60 + 20)
        line([(cx + r*0.45*math.cos(a), cy + r*0.45*math.sin(a)),
              (cx + r*math.cos(a), cy + r*math.sin(a))],
             fill=(255, 214, 80), width=9)

# ears
d.polygon([(238, 300), (196, 96), (392, 190)], fill=ORANGE, outline=OUT)
d.polygon([(622, 300), (664, 96), (468, 190)], fill=ORANGE, outline=OUT)
d.polygon([(252, 262), (232, 150), (348, 206)], fill=(250, 170, 175))
d.polygon([(608, 262), (628, 150), (512, 206)], fill=(250, 170, 175))
# tilted innocent halo
d.arc([330, 66, 540, 150], start=0, end=360, fill=(255, 220, 90), width=17)

# head
ell([206, 168, 654, 596], fill=ORANGE, outline=OUT, width=8)
# forehead stripes
for x, ln in ((360, 64), (430, 78), (500, 64)):
    line([(x, 186), (x, 186 + ln)], fill=DARK, width=16)
for x, y in ((232, 380), (628, 380)):
    line([(x, y), (x + (44 if x < 430 else -44), y + 16)], fill=DARK, width=13)
# muzzle
ell([312, 428, 548, 582], fill=CREAM)
# huge innocent eyes, glancing up-left away from the screen
for cx in (338, 522):
    ell([cx-64, 322, cx+64, 462], fill=(255, 255, 255), outline=OUT, width=6)
    ell([cx-42, 330, cx+22, 430], fill=(38, 92, 60))       # iris, shifted up-left
    ell([cx-30, 344, cx+6, 416], fill=(14, 16, 20))        # pupil
    ell([cx-26, 340, cx+2, 372], fill=(255, 255, 255))     # sparkle
    ell([cx-8, 398, cx+10, 416], fill=(255, 255, 255))
# raised worried brows
d.arc([272, 286, 404, 360], start=200, end=335, fill=OUT, width=11)
d.arc([456, 286, 588, 360], start=205, end=340, fill=OUT, width=11)
# nose + tiny "o" mouth of denial
d.polygon([(404, 470), (456, 470), (430, 498)], fill=(238, 110, 130), outline=OUT)
ell([408, 508, 452, 556], fill=(120, 44, 40), outline=OUT, width=5)
ell([420, 534, 440, 552], fill=(250, 150, 160))
# blush + whiskers
ell([238, 452, 322, 500], fill=(250, 150, 130, 130))
ell([538, 452, 622, 500], fill=(250, 150, 130, 130))
for sgn, x0 in ((-1, 330), (1, 530)):
    for dy, tilt in ((-26, -34), (0, 0), (26, 34)):
        line([(x0, 496 + dy // 2), (x0 + sgn * 168, 496 + dy + tilt)],
             fill=(255, 250, 240), width=6)

# stray typed letters escaping from the planted paw
for ch, x, y, s, ang in (("a", 742, 700, 44, -14), ("s", 800, 648, 38, 10),
                         ("d", 856, 606, 34, -8), (";", 906, 566, 40, 14)):
    layer = Image.new("RGBA", (90, 90), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.text((22, 18), ch, font=font(MONO, s), fill=(140, 255, 190, 235))
    img.paste(Image.alpha_composite(img.crop((x, y, x+90, y+90)).convert("RGBA"),
                                    layer.rotate(ang, resample=Image.BICUBIC)).convert("RGB"), (x, y))

img.save("entry.png", optimize=True)
print("saved", img.size)
