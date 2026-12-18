#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic)."""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#fbbf24"; ACCENT2 = "#38bdf8"; BG = "#141003"; TITLE = 'ARA 1722 · Hydration Planner'; SUB = 'Bottle level gauge'; CARDS = [('SWEAT LOSS', '2.73 L'), ('DURING', '1.60 L'), ('BOTTLES 750 ML', '3')]; HERO = "bottle"
def font(size, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()
def hx(c): return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), hx(BG)); d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        f = y / H; d.line([(0, y), (W, y)], fill=tuple(int(hx(BG)[i] + 26 * f) for i in range(3)))
    d.ellipse([-200, -240, 440, 300], fill=hx(ACCENT) + (52,))
    d.ellipse([840, 430, 1380, 920], fill=hx(ACCENT2) + (42,))
    d.rounded_rectangle([48, 36, 620, 92], 28, fill=(255, 255, 255, 18), outline=(255, 255, 255, 45))
    d.text((72, 50), TITLE, font=font(25, True), fill=(240, 248, 255))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x + 60, 92], 28, fill=hx(ACCENT) if i == 0 else (255, 255, 255, 20))
        d.text((x + 16, 52), lab, font=font(20, True), fill=(8, 12, 16) if i == 0 else (225, 240, 250))
    d.text((52, 118), SUB, font=font(30, True), fill=(242, 250, 255))
    d.rounded_rectangle([48, 180, 700, 690], 32, fill=(255, 255, 255, 15), outline=hx(ACCENT) + (140,), width=2)
    hero(d, t)
    for i, (lab, val) in enumerate(CARDS):
        y = 180 + i * 132
        d.rounded_rectangle([732, y, 1152, y + 112], 28, fill=(255, 255, 255, 17), outline=(255, 255, 255, 45))
        d.text((762, y + 18), lab, font=font(19, True), fill=hx(ACCENT))
        d.text((762, y + 48), val, font=font(38, True), fill=(255, 255, 255))
    d.rounded_rectangle([732, 576, 1152, 690], 28, fill=hx(ACCENT) + (36,), outline=hx(ACCENT) + (150,))
    d.text((762, 600), "127.0.0.1 · EN / PT / ES", font=font(23, True), fill=(240, 250, 255))
    d.text((762, 640), "local · private · offline", font=font(20), fill=(205, 225, 240))
    return img
def hero(d, t):
    # bottle with amber-blue liquid level
    d.rounded_rectangle([300, 232, 430, 660], 46, outline=hx(ACCENT) + (230,), width=5, fill=(255, 255, 255, 14))
    d.polygon([(322, 232), (408, 232), (392, 188), (338, 188)], fill=(255, 255, 255, 20), outline=hx(ACCENT) + (230,))
    d.rounded_rectangle([334, 150, 396, 190], 12, fill=hx(ACCENT))
    lvl = 660 - int(300 * (0.55 + 0.25 * t))
    d.rounded_rectangle([312, lvl, 418, 648], 38, fill=hx(ACCENT2) + (205,))
    d.ellipse([312, lvl - 16, 418, lvl + 16], fill=hx(ACCENT) + (220,))
    for i, lab in enumerate(["750", "500", "250", "0 ml"]):
        y = 300 + i * 108
        d.line([(452, y), (500, y)], fill=(255, 255, 255, 170), width=4)
        d.text((512, y - 13), lab, font=font(21), fill=(216, 196, 154))
    for (x, y, r) in [(170, 300, 13), (135, 400, 9), (185, 490, 11), (145, 580, 8)]:
        d.ellipse([x - r, y - r, x + r, y + r], fill=hx(ACCENT2) + (220,))
    d.text((96, 232), "2.73 L", font=font(46, True), fill=hx(ACCENT))

def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True, append_images=frames[1:], duration=140, loop=0)
    print("assets ok")
if __name__ == "__main__": main()
