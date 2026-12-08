from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).parent.parent
OUT = ROOT / "report/blog/images/deepseek-v41-flash-100k-completion-token-rate-labeled.png"
FONT = next(
    path for path in (
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ) if Path(path).is_file()
)
rows = [
    ("Telnyx", 215.2, "n=8", "#00d7a4"),
    ("Fireworks", 167.8, "n=10", "#777773"),
    ("Together AI", 162.2, "n=2", "#777773"),
    ("Baseten", 134.0, "n=1", "#777773"),
]

W, H = 2800, 1520
im = Image.new("RGB", (W, H), "#050505")
draw = ImageDraw.Draw(im)


def label(x, y, value, size, fill="#f9f9f4", bold=False):
    draw.text((x, y), value, font=ImageFont.truetype(FONT, size), fill=fill, stroke_width=1 if bold else 0)


label(144, 93, "telnyx", 56, bold=True)
label(144, 260, "Long-context completion-token rate", 101, bold=True)
label(144, 430, "~100K input, 1K requested output. Median tok/s; higher is better.", 49, "#aaa9a3")
draw.line((144, 550, W - 144, 550), fill="#333333", width=2)

bar_x = 585
for index, (name, value, count, color) in enumerate(rows):
    y = 605 + index * 184
    label(144, y + 15, name, 61, "#00d7a4" if name == "Telnyx" else "#f9f9f4", name == "Telnyx")
    width = round(1190 * value / 225)
    draw.rounded_rectangle((bar_x, y, bar_x + width, y + 86), radius=9, fill=color)
    label(bar_x + width + 24, y + 10, f"{value:.1f}", 68, bold=True)
    label(2380, y + 24, count, 44, "#aaa9a3")
    draw.line((144, y + 144, W - 144, y + 144), fill="#252525", width=2)

label(144, 1390, "Reported completion tokens include reasoning; rate starts at first model activity.", 38, "#aaa9a3")
label(144, 1445, "Answered requests only. Together and Baseten have small samples in this profile.", 38, "#aaa9a3")
im.save(OUT, optimize=True)
print(OUT)
