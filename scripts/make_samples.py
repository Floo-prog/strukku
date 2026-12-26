"""Generate 3 fictional receipt images (no real data) for demo/tests.
1) warung_clean.png   — clean receipt, arithmetic consistent
2) cafe_tax.png       — receipt with tax + discount
3) warung_blurry.png  — tricky case: blurred + faded total line (model may err;
                        the checker must flag it, human corrects)
Run: python3 scripts/make_samples.py
"""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "samples"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
def font(s): return ImageFont.truetype(FONT, s)

def receipt(lines, name, blur=0, fade_last=0):
    w, lh = 520, 30
    img = Image.new("RGB", (w, lh * len(lines) + 40), "white")
    d = ImageDraw.Draw(img)
    for i, (text, bold) in enumerate(lines):
        grey = 200 if (fade_last and i >= len(lines) - fade_last) else 0
        d.text((24, 20 + i * lh), text, fill=(grey, grey, grey), font=font(21 if bold else 19))
    if blur: img = img.filter(ImageFilter.GaussianBlur(blur))
    img.save(OUT / name); print("wrote", OUT / name)

receipt([("WARUNG MAKAN SEDERHANA",1),("Jl. Contoh No. 1, Jakarta",0),
         ("26-12-2026 19:42",0),("-"*34,0),
         ("Nasi Ayam      2 x 18000  36000",0),("Es Teh         2 x  5000  10000",0),
         ("Kerupuk        1 x  3000   3000",0),("-"*34,0),
         ("SUBTOTAL                  49000",0),("TOTAL                     49000",1),
         ("TUNAI                     50000",0),("KEMBALI                    1000",0)],
        "warung_clean.png")

receipt([("KOPI CONTOH",1),("26-12-2026 10:15",0),("-"*34,0),
         ("Kopi Susu      1 x 22000  22000",0),("Roti Bakar     1 x 15000  15000",0),
         ("-"*34,0),("SUBTOTAL                  37000",0),
         ("DISKON 10%                -3700",0),("PB1 10%                    3330",0),
         ("TOTAL                     36630",1)], "cafe_tax.png")

# Tricky: same warung but blurred/faded; printed TOTAL is wrong on purpose
# (49000 items vs 46000 printed) so the arithmetic checker must flag it.
receipt([("WARUNG MAKAN SEDERHANA",1),("26-12-2026 19:42",0),("-"*34,0),
         ("Nasi Ayam      2 x 18000  36000",0),("Es Teh         2 x  5000  10000",0),
         ("Kerupuk        1 x  3000   3000",0),("-"*34,0),
         ("SUBTOTAL                  49000",0),("TOTAL                     46000",1)],
        "warung_blurry.png", blur=1.6, fade_last=2)
