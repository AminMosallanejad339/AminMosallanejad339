from PIL import Image, ImageDraw, ImageFont, ImageFilter

BANNER = "banner.png"
OUTPUT = "intro.gif"
W, H = 1400, 486
GIF_W, GIF_H = 1200, 270
FRAME_MS = 90
NEON_GREEN = (100, 255, 170)
NEON_CYAN = (0, 225, 245)
WHITE = (235, 248, 250)
MUTED = (105, 165, 170)
BG_TOP = (2, 9, 18)
BG_BOTTOM = (4, 22, 32)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"


def load_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def gradient(size):
    width, height = size
    image = Image.new("RGB", size)
    draw = ImageDraw.Draw(image)
    for y in range(height):
        t = y / max(1, height - 1)
        color = tuple(round(BG_TOP[i] * (1 - t) + BG_BOTTOM[i] * t) for i in range(3))
        draw.line((0, y, width, y), fill=color)
    return image


def add_neon_text(image, xy, text, font, color, glow_radius=13, anchor=None):
    layer = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    draw.text(xy, text, font=font, fill=(*color, 255), anchor=anchor,
              stroke_width=1, stroke_fill=(*color, 210))
    glow = layer.filter(ImageFilter.GaussianBlur(glow_radius))
    image.alpha_composite(glow)
    image.alpha_composite(layer)


def make_banner():
    image = gradient((W, H)).convert("RGBA")
    decor = Image.new("RGBA", image.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(decor)
    d.rounded_rectangle((28, 26, W - 28, H - 26), radius=38,
                        outline=(0, 205, 220, 150), width=3)
    d.rounded_rectangle((42, 40, W - 42, H - 40), radius=30,
                        outline=(70, 255, 175, 45), width=1)
    d.line((75, 28, 330, 28), fill=(70, 255, 175, 230), width=5)
    d.line((W - 330, H - 29, W - 75, H - 29), fill=(0, 220, 240, 190), width=4)
    d.line((180, 376, W - 180, 376), fill=(25, 100, 105, 190), width=3)
    d.rounded_rectangle((180, 372, 350, 380), radius=4, fill=(90, 255, 170, 230))
    image = Image.alpha_composite(image, decor)

    title = "HELLO, I'M AMIN MOSALLANEJAD"
    subtitle = "INTERDISCIPLINARY ENGINEER  •  DATA PROFESSIONAL"
    title_font = load_font(FONT_BOLD, 64)
    subtitle_font = load_font(FONT_BOLD, 27)
    draw = ImageDraw.Draw(image)
    box = draw.textbbox((0, 0), title, font=title_font)
    title_x = (W - (box[2] - box[0])) // 2
    add_neon_text(image, (title_x, 155), title, title_font, NEON_GREEN, 16)

    # Cyan accent underline and high-contrast subtitle.
    accent = Image.new("RGBA", image.size, (0, 0, 0, 0))
    ad = ImageDraw.Draw(accent)
    ad.rounded_rectangle((W // 2 - 210, 254, W // 2 + 210, 260),
                         radius=3, fill=(*NEON_CYAN, 220))
    image = Image.alpha_composite(image, accent)
    draw = ImageDraw.Draw(image)
    sb = draw.textbbox((0, 0), subtitle, font=subtitle_font)
    sx = (W - (sb[2] - sb[0])) // 2
    draw.text((sx, 293), subtitle, font=subtitle_font, fill=WHITE,
              stroke_width=0)
    image.convert("RGB").save(BANNER, optimize=True)


def make_gif_frame(headline, subtitle, progress, cursor=True):
    image = gradient((GIF_W, GIF_H)).convert("RGBA")
    decor = Image.new("RGBA", image.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(decor)
    d.rounded_rectangle((26, 18, GIF_W - 26, GIF_H - 18), radius=22,
                        outline=(0, 205, 220, 105), width=2)
    d.line((55, 19, 235, 19), fill=(70, 255, 175, 210), width=3)
    d.line((GIF_W - 235, GIF_H - 19, GIF_W - 55, GIF_H - 19),
           fill=(0, 220, 240, 180), width=3)
    image = Image.alpha_composite(image, decor)

    headline_font = load_font(FONT_BOLD, 36)
    subtitle_font = load_font(FONT_REGULAR, 19)
    micro_font = load_font(FONT_MONO, 11)
    draw = ImageDraw.Draw(image)
    box = draw.textbbox((0, 0), headline, font=headline_font)
    x = max(55, (GIF_W - (box[2] - box[0])) // 2)
    y = 76
    add_neon_text(image, (x, y), headline, headline_font, NEON_GREEN, 9)
    draw = ImageDraw.Draw(image)
    if cursor:
        cursor_x = min(x + box[2] - box[0] + 6, GIF_W - 55)
        draw.rounded_rectangle((cursor_x, y + 7, cursor_x + 3, y + 43),
                               radius=1, fill=(*NEON_CYAN, 255))

    sb = draw.textbbox((0, 0), subtitle, font=subtitle_font)
    sx = (GIF_W - (sb[2] - sb[0])) // 2
    draw.text((sx, 143), subtitle, font=subtitle_font, fill=WHITE)

    left, right, py = 145, GIF_W - 145, 210
    draw.rounded_rectangle((left, py, right, py + 3), radius=2,
                           fill=(28, 76, 82, 255))
    px = int(left + (right - left) * max(0.0, min(1.0, progress)))
    draw.rounded_rectangle((left, py, max(left + 2, px), py + 3),
                           radius=2, fill=(*NEON_GREEN, 255))
    draw.text((left, 229), "AMIN MOSALLANEJAD  /  PROFILE",
              font=micro_font, fill=MUTED)
    draw.text((right - 45, 229), "INTRO", font=micro_font, fill=MUTED)
    return image.convert("RGB")


def make_intro():
    scenes = [
        ("HELLO, I'M AMIN MOSALLANEJAD", "Interdisciplinary engineer • Data professional"),
        ("CHEMICAL ENGINEERING • BIOTECHNOLOGY", "An interdisciplinary academic foundation"),
        ("17+ YEARS OF INDUSTRIAL EXPERIENCE", "Utility operations • Process engineering • South Pars"),
        ("DATA SCIENCE • DATA ENGINEERING", "Turning complex operational data into insight"),
        ("BIOINFORMATICS • MULTI-OMICS", "Exploring metagenomics and computational biology"),
        ("OPEN TO GLOBAL OPPORTUNITIES", "Research collaboration • Engineering • Data roles"),
    ]
    frames = []
    for idx, (headline, subtitle) in enumerate(scenes):
        total = len(headline)
        for end in range(1, total + 1):
            frame = make_gif_frame(headline[:end], subtitle,
                                   (idx + end / total) / len(scenes),
                                   cursor=(end < total))
            frames.extend([frame] * 2)
        final = make_gif_frame(headline, subtitle, (idx + 1) / len(scenes), False)
        frames.extend([final] * 12)
    palette_frames = [frame.quantize(colors=112, method=Image.Quantize.MEDIANCUT)
                      for frame in frames]
    palette_frames[0].save(
        OUTPUT, save_all=True, append_images=palette_frames[1:],
        duration=FRAME_MS, loop=0, optimize=True, disposal=2
    )


if __name__ == "__main__":
    make_banner()
    make_intro()
