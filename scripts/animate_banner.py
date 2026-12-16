from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUTPUT = "intro.gif"
W, H = 1200, 270
FRAME_MS = 105
CHAR_STEP_FRAMES = 2       # slow, readable character-by-character reveal
HOLD_FRAMES = 16           # pause after each complete line
TRANSITION_FRAMES = 7
BG_TOP = (4, 10, 22)
BG_BOTTOM = (7, 27, 35)
NEON = (112, 255, 202)
WHITE = (218, 235, 239)
MUTED = (105, 154, 158)

FONT_REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
try:
    headline_font = ImageFont.truetype(FONT_REGULAR, 34)
    subtitle_font = ImageFont.truetype(FONT_REGULAR, 19)
    micro_font = ImageFont.truetype(FONT_MONO, 12)
except OSError:
    headline_font = ImageFont.load_default()
    subtitle_font = ImageFont.load_default()
    micro_font = ImageFont.load_default()

scenes = [
    ("HELLO, I'M AMIN MOSALLANEJAD", "Interdisciplinary engineer • Data professional"),
    ("CHEMICAL ENGINEERING  •  BIOTECHNOLOGY", "An interdisciplinary academic foundation"),
    ("17+ YEARS OF INDUSTRIAL EXPERIENCE", "Utility operations • Process engineering • South Pars"),
    ("DATA SCIENCE  •  DATA ENGINEERING", "Turning complex operational data into insight"),
    ("BIOINFORMATICS  •  MULTI-OMICS", "Currently exploring metagenomics and computational biology"),
    ("OPEN TO GLOBAL OPPORTUNITIES", "Research collaboration • Engineering • Data roles"),
]

background = Image.new("RGB", (W, H))
bg_draw = ImageDraw.Draw(background)
for y in range(H):
    t = y / (H - 1)
    color = tuple(round(BG_TOP[k] * (1 - t) + BG_BOTTOM[k] * t) for k in range(3))
    bg_draw.line((0, y, W, y), fill=color)

def base_frame():
    frame = background.convert("RGBA")
    decor = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(decor)
    d.rounded_rectangle((38, 24, W - 38, H - 24), radius=20,
                        outline=(65, 190, 160, 65), width=1)
    d.line((72, 25, 250, 25), fill=(100, 255, 195, 115), width=2)
    d.line((W - 250, H - 25, W - 72, H - 25), fill=(100, 255, 195, 75), width=2)
    return Image.alpha_composite(frame, decor)

def make_frame(headline, subtitle, progress, cursor=True):
    frame = base_frame()
    draw = ImageDraw.Draw(frame)
    visible = headline
    box = draw.textbbox((0, 0), visible, font=headline_font)
    while box[2] - box[0] > W - 150 and len(visible) > 4:
        visible = visible[:-1]
        box = draw.textbbox((0, 0), visible, font=headline_font)
    x = (W - (box[2] - box[0])) // 2
    y = 82

    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.text((x, y), visible, font=headline_font,
            fill=(90, 255, 195, 180), stroke_width=1,
            stroke_fill=(90, 255, 195, 120))
    frame = Image.alpha_composite(frame, glow.filter(ImageFilter.GaussianBlur(8)))
    draw = ImageDraw.Draw(frame)
    draw.text((x, y), visible, font=headline_font, fill=NEON)

    if cursor:
        cursor_x = min(x + (box[2] - box[0]) + 5, W - 78)
        draw.rounded_rectangle((cursor_x, y + 8, cursor_x + 2, y + 43),
                               radius=1, fill=(150, 255, 220, 230))

    sb = draw.textbbox((0, 0), subtitle, font=subtitle_font)
    sx = (W - (sb[2] - sb[0])) // 2
    draw.text((sx, 151), subtitle, font=subtitle_font, fill=WHITE)

    # Minimal progress line, with a soft luminous leading edge.
    left, right, py = 180, W - 180, 218
    draw.rounded_rectangle((left, py, right, py + 2), radius=1, fill=(35, 67, 72))
    px = int(left + (right - left) * max(0.0, min(1.0, progress)))
    draw.rounded_rectangle((left, py, max(left + 1, px), py + 2),
                           radius=1, fill=NEON)
    draw.text((left, 232), "AMIN MOSALLANEJAD  /  PROFILE", font=micro_font, fill=MUTED)
    draw.text((right - 62, 232), "INTRO", font=micro_font, fill=MUTED)
    return frame.convert("RGB")

def reveal_frames(headline, subtitle, scene_index):
    # Reveal text character by character, retaining spaces so words flow naturally.
    frames = []
    total = max(1, len(headline))
    for end in range(1, total + 1):
        visible = headline[:end]
        progress = (scene_index + end / total) / len(scenes)
        frame = make_frame(visible, subtitle, progress, cursor=(end < total))
        frames.extend([frame] * CHAR_STEP_FRAMES)
    final = make_frame(headline, subtitle, (scene_index + 1) / len(scenes), cursor=False)
    frames.extend([final] * HOLD_FRAMES)
    return frames

frames = []
for idx, (headline, subtitle) in enumerate(scenes):
    current = reveal_frames(headline, subtitle, idx)
    if frames:
        previous = frames[-1]
        first = current[0]
        for step in range(1, TRANSITION_FRAMES + 1):
            alpha = step / (TRANSITION_FRAMES + 1)
            frames.append(Image.blend(previous, first, alpha))
    frames.extend(current)

# Palette conversion keeps the animated introduction suitable for a GitHub README.
frames = [im.quantize(colors=96, method=Image.Quantize.MEDIANCUT) for im in frames]
frames[0].save(OUTPUT, save_all=True, append_images=frames[1:],
               duration=FRAME_MS, loop=0, optimize=True, disposal=2)
