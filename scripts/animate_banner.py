from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import math

SOURCE = "banner.png"
OUTPUT = "banner.gif"
FRAMES = 20
DURATION = 140
MAX_WIDTH = 1200

base = Image.open(SOURCE).convert("RGB")
if base.width > MAX_WIDTH:
    h = round(base.height * MAX_WIDTH / base.width)
    base = base.resize((MAX_WIDTH, h), Image.Resampling.LANCZOS)

w, h = base.size
frames = []
for i in range(FRAMES):
    phase = 2 * math.pi * i / FRAMES
    zoom = 1.025 + 0.012 * (1 - math.cos(phase)) / 2
    nw, nh = round(w * zoom), round(h * zoom)
    enlarged = base.resize((nw, nh), Image.Resampling.LANCZOS)
    dx = (nw - w) * (0.5 + 0.12 * math.sin(phase))
    dy = (nh - h) * (0.5 + 0.08 * math.cos(phase))
    frame = enlarged.crop((round(dx), round(dy), round(dx) + w, round(dy) + h)).convert("RGBA")

    # A restrained moving light sweep adds a cinematic sheen without obscuring the poster.
    sweep = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(sweep)
    center = int((-0.35 + 1.7 * i / (FRAMES - 1)) * w)
    band = max(24, w // 18)
    draw.polygon([(center-band, 0), (center, 0), (center+band*2, h), (center+band, h)],
                 fill=(170, 220, 255, 24))
    sweep = sweep.filter(ImageFilter.GaussianBlur(max(8, w // 100)))
    frame = Image.alpha_composite(frame, sweep).convert("RGB")
    frame = ImageEnhance.Contrast(frame).enhance(1.025)
    frames.append(frame.quantize(colors=128, method=Image.Quantize.MEDIANCUT))

frames[0].save(OUTPUT, save_all=True, append_images=frames[1:],
               duration=DURATION, loop=0, optimize=True, disposal=2)
