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


# Build a separate animated introduction strip for the profile README.
# The intro uses neon typography and a sequential cinematic message reveal.
INTRO_OUTPUT = "intro.gif"
CW, CH = 1200, 300
INTRO_FRAMES = 72
HOLD = 20
NEON = (100, 255, 190)
BG_TOP = (5, 12, 24)
BG_BOTTOM = (8, 28, 38)

try:
    from PIL import ImageFont
    font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    title_font = ImageFont.truetype(font_path, 54)
    body_font = ImageFont.truetype(font_path, 29)
except OSError:
    title_font = ImageFont.load_default()
    body_font = ImageFont.load_default()

scenes = [
    ("HELLO, I'M AMIN MOSALLANEJAD", "A multidisciplinary engineer and data professional"),
    ("CHEMICAL ENGINEERING  •  BIOTECHNOLOGY", "An interdisciplinary academic foundation"),
    ("17+ YEARS OF INDUSTRIAL EXPERIENCE", "Utility operations • Process engineering • South Pars"),
    ("DATA SCIENCE  •  DATA ENGINEERING", "Turning complex operational data into insight"),
    ("BIOINFORMATICS  •  MULTI-OMICS", "Currently exploring metagenomics and computational biology"),
    ("OPEN TO GLOBAL OPPORTUNITIES", "Research collaboration • Engineering • Data roles"),
]

intro_frames = []
for scene_index, (headline, subtitle) in enumerate(scenes):
    for step in range(HOLD):
        frame = Image.new("RGB", (CW, CH))
        draw_bg = ImageDraw.Draw(frame)
        for y in range(CH):
            t = y / max(1, CH - 1)
            col = tuple(round(BG_TOP[k] * (1-t) + BG_BOTTOM[k] * t) for k in range(3))
            draw_bg.line((0, y, CW, y), fill=col)

        # Subtle moving neon light line and restrained frame accents.
        overlay = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
        od = ImageDraw.Draw(overlay)
        progress = (scene_index * HOLD + step) / (len(scenes) * HOLD - 1)
        xline = int(80 + progress * (CW - 160))
        od.rounded_rectangle((56, 34, CW-56, CH-34), radius=22,
                             outline=(75, 235, 180, 90), width=2)
        od.line((xline-90, 36, xline+90, 36), fill=(90, 255, 195, 190), width=3)
        overlay = overlay.filter(ImageFilter.GaussianBlur(1.2))
        frame = Image.alpha_composite(frame.convert("RGBA"), overlay)
        draw = ImageDraw.Draw(frame)

        # Soft glow behind the headline.
        hb = draw.textbbox((0, 0), headline, font=title_font)
        tw = hb[2] - hb[0]
        if tw > CW - 140:
            scale = (CW - 140) / tw
            headline_font = ImageFont.truetype(font_path, max(24, int(54 * scale)))
        else:
            headline_font = title_font
        hb = draw.textbbox((0, 0), headline, font=headline_font)
        tx = (CW - (hb[2] - hb[0])) // 2
        ty = 92
        glow = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        gd.text((tx, ty), headline, font=headline_font, fill=(70, 255, 180, 170),
                stroke_width=2, stroke_fill=(70, 255, 180, 110))
        glow = glow.filter(ImageFilter.GaussianBlur(10))
        frame = Image.alpha_composite(frame, glow)
        draw = ImageDraw.Draw(frame)
        draw.text((tx, ty), headline, font=headline_font, fill=NEON)

        sb = draw.textbbox((0, 0), subtitle, font=body_font)
        sx = (CW - (sb[2] - sb[0])) // 2
        draw.text((sx, 184), subtitle, font=body_font, fill=(220, 238, 242))
        # Animated scanning cursor under the subtitle.
        cursor_x = int(180 + (CW - 360) * (step / (HOLD - 1)))
        draw.rounded_rectangle((180, 238, CW-180, 242), radius=2, fill=(30, 65, 72))
        draw.rounded_rectangle((180, 238, cursor_x, 242), radius=2, fill=NEON)
        intro_frames.append(frame.convert("RGB").quantize(colors=128, method=Image.Quantize.MEDIANCUT))

intro_frames[0].save(INTRO_OUTPUT, save_all=True, append_images=intro_frames[1:],
                     duration=125, loop=0, optimize=True, disposal=2)
