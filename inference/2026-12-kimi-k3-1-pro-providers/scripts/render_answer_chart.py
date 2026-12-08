from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).parent.parent
OUT = ROOT / "report/blog/images/kimi-k31-pro-89k-first-visible-answer-labeled.png"
W, H = 2800, 1500
BG = "#050505"
WHITE = "#f9f9f4"
MUTED = "#aaa9a3"
GREY = "#777773"
GREEN = "#00d7a4"
FONT = next(
    path for path in (
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ) if Path(path).is_file()
)

rows = [
    ("Telnyx", 17.77, "10/10 answered", GREEN),
    ("Baseten", 21.22, "2/10 answered*", GREY),
    ("Fireworks", 65.94, "8/10 answered", GREY),
    ("Together AI", 60.72, "6/10 answered", GREY),
]

im = Image.new("RGB", (W, H), BG)
draw = ImageDraw.Draw(im)


def label(x, y, value, size, fill=WHITE, bold=False):
    draw.text((x, y), value, font=ImageFont.truetype(FONT, size), fill=fill, stroke_width=1 if bold else 0)


label(144, 92, "telnyx", 56, WHITE, True)
label(144, 260, "The wait for visible answer text", 110, WHITE, True)
label(144, 430, "Median TTFA, ~89K input tokens, long answer requested. Lower is better.", 49, MUTED)
draw.line((144, 550, W - 144, 550), fill="#333333", width=2)

start_y = 605
bar_x = 585
max_width = 1160
for index, (name, value, count, color) in enumerate(rows):
    y = start_y + index * 184
    label(144, y + 17, name, 64, GREEN if name == "Telnyx" else WHITE, name == "Telnyx")
    width = round(max_width * value / 70)
    draw.rounded_rectangle((bar_x, y, bar_x + width, y + 86), radius=9, fill=color)
    label(bar_x + width + 27, y + 9, f"{value:.2f}s", 68, WHITE, True)
    label(2350, y + 24, count, 43, MUTED)
    draw.line((144, y + 144, W - 144, y + 144), fill="#252525", width=2)

label(144, 1397, "*Baseten returned eight HTTP 429 responses in this profile; answered-only median, n=2.", 37, MUTED)
im.save(OUT, optimize=True)
print(OUT)
