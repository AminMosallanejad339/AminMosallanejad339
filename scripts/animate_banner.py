from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUTPUT = "intro.gif"
W, H = 1200, 300
HOLD_FRAMES = 28       # 2.8 seconds per message
TRANSITION_FRAMES = 10 # gentle cross-fade between messages
FRAME_MS = 100
NEON = (100, 255, 190)
BG_TOP = (5, 12, 24)
BG_BOTTOM = (8, 28, 38)

font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
try:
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

# Build the dark cinematic background once; only the light sweep moves.
background = Image.new("RGB", (W, H))
bg_draw = ImageDraw.Draw(background)
for y in range(H):
    t = y / (H - 1)
    color = tuple(round(BG_TOP[k] * (1 - t) + BG_BOTTOM[k] * t) for k in range(3))
    bg_draw.line((0, y, W, y), fill=color)

def render_scene(headline, subtitle, phase):
    frame = background.convert("RGBA")
    accents = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ad = ImageDraw.Draw(accents)
    ad.rounded_rectangle((56, 34, W-56, H-34), radius=22,
                         outline=(75, 235, 180, 90), width=2)
    x = int(80 + phase * (W - 160))
    ad.line((x-90, 36, x+90, 36), fill=(90, 255, 195, 190), width=3)
    frame = Image.alpha_composite(frame, accents.filter(ImageFilter.GaussianBlur(1.2)))

    draw = ImageDraw.Draw(frame)
    font = title_font
    box = draw.textbbox((0, 0), headline, font=font)
    if box[2] - box[0] > W - 140:
        font = ImageFont.truetype(font_path, max(24, int(54 * (W - 140) / (box[2] - box[0]))))
    box = draw.textbbox((0, 0), headline, font=font)
    tx = (W - (box[2] - box[0])) // 2
    ty = 92

    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.text((tx, ty), headline, font=font, fill=(70, 255, 180, 170),
            stroke_width=2, stroke_fill=(70, 255, 180, 110))
    frame = Image.alpha_composite(frame, glow.filter(ImageFilter.GaussianBlur(10)))
    draw = ImageDraw.Draw(frame)
    draw.text((tx, ty), headline, font=font, fill=NEON)

    sb = draw.textbbox((0, 0), subtitle, font=body_font)
    sx = (W - (sb[2] - sb[0])) // 2
    draw.text((sx, 184), subtitle, font=body_font, fill=(220, 238, 242))
    draw.rounded_rectangle((180, 238, W-180, 242), radius=2, fill=(30, 65, 72))
    cursor = int(180 + (W - 360) * phase)
    draw.rounded_rectangle((180, 238, cursor, 242), radius=2, fill=NEON)
    return frame.convert("RGB")

scene_images = [
    [render_scene(head, sub, i / (HOLD_FRAMES - 1)) for i in range(HOLD_FRAMES)]
    for head, sub in scenes
]

frames = []
frames.extend(scene_images[0])
for idx in range(1, len(scene_images)):
    previous = scene_images[idx - 1][-1]
    current = scene_images[idx][0]
    for step in range(1, TRANSITION_FRAMES + 1):
        alpha = step / (TRANSITION_FRAMES + 1)
        frames.append(Image.blend(previous, current, alpha))
    frames.extend(scene_images[idx])

# Keep the animation compact while preserving smooth cross-fades.
frames = [im.quantize(colors=128, method=Image.Quantize.MEDIANCUT) for im in frames]
frames[0].save(OUTPUT, save_all=True, append_images=frames[1:],
               duration=FRAME_MS, loop=0, optimize=True, disposal=2)
