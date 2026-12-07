#!/usr/bin/env python3
"""Compose the ORA! 1080 × 1440 editorial card from a JSON brief."""

import argparse
import json
import re
from pathlib import Path

from PIL import Image, ImageColor, ImageDraw, ImageFilter, ImageFont, ImageOps

SIZE = (1080, 1440)
WHITE = "#FFFFFF"
YELLOW = "#FFD957"
BLACK = "#000000"
ASSETS = Path(__file__).resolve().parents[1] / "assets"
POPPINS = "Poppins-Black.ttf"
SERIF = {"regular": "DroidSerif-Regular.ttf", "bold": "DroidSerif-Bold.ttf"}
SANS = {"regular": POPPINS, "bold": POPPINS}
TEXT_COLORS = {"regular": WHITE, "bold": YELLOW}


def open_image(path, mode):
    with Image.open(path) as image:
        return ImageOps.exif_transpose(image).convert(mode)


def apply_shade(image, stops, left_only=False):
    rows = Image.new("L", (1, SIZE[1]))
    for (start, first), (end, last) in zip(stops, stops[1:]):
        for y in range(start, end + 1):
            rows.putpixel((0, y), round(first + (last - first) * (y - start) / (end - start)))
    mask = rows.resize(SIZE)
    if left_only:
        ramp = Image.new("L", (SIZE[0], 1))
        for x in range(SIZE[0]):
            ramp.putpixel((x, 0), round(255 * min(1, max(0, (720 - x) / 330))))
        from PIL import ImageChops

        mask = ImageChops.multiply(mask, ramp.resize(SIZE))
    image.paste(BLACK, (0, 0, *SIZE), mask)


def subject_layer(canvas, path, box, centered=False):
    subject = open_image(path, "RGBA")
    alpha = subject.getchannel("A")
    if alpha.getextrema() == (255, 255):
        raise ValueError("Il ritratto separato deve avere uno sfondo trasparente.")
    bounds = alpha.getbbox()
    if bounds is None:
        raise ValueError("Il ritratto PNG è interamente trasparente.")
    left, top, right, bottom = box
    if right <= left or bottom <= top:
        raise ValueError("portrait_box deve avere larghezza e altezza positive.")
    subject = ImageOps.contain(subject.crop(bounds), (right - left, bottom - top), Image.Resampling.LANCZOS)
    layer = Image.new("RGBA", SIZE)
    x = (left + right - subject.width) // 2 if centered else right - subject.width
    layer.paste(subject, (x, bottom - subject.height))
    canvas.alpha_composite(layer)


def tokens_line(runs, fonts, width):
    lines = []
    line = []
    pending_space = []
    word = []

    def width_of(parts):
        return sum(fonts[style].getlength(text) for text, style in merge_runs(parts))

    def add_word():
        nonlocal line, word, pending_space
        if not word:
            return
        candidate = line + (pending_space if line else []) + word
        if line and width_of(candidate) > width:
            lines.append(line)
            line = word
        else:
            line = candidate
        pending_space = []
        word = []

    for text, style in runs:
        for token in re.findall(r"[^\S\n]+|\n|[^\s]+", text):
            if token == "\n":
                add_word()
                lines.append(line)
                line, pending_space = [], []
            elif token.isspace():
                add_word()
                pending_space.append((" ", style))
            else:
                word.append((token, style))
    add_word()
    lines.append(line)
    return [(merge_runs(parts), width_of(parts)) for parts in lines]


def merge_runs(parts):
    merged = []
    for text, style in parts:
        if merged and merged[-1][1] == style:
            merged[-1] = (merged[-1][0] + text, style)
        else:
            merged.append((text, style))
    return merged


def layout_blocks(blocks, paths, width, height, sizes, spacing, label):
    for size in sizes:
        fonts = {style: ImageFont.truetype(str(ASSETS / path), size) for style, path in paths.items()}
        pitch = round(size * spacing)
        lines = [line for block in blocks for line in tokens_line(block, fonts, width)]
        if all(length <= width for _, length in lines) and len(lines) * pitch <= height:
            return lines, fonts, pitch
    raise ValueError(f"Il testo di «{label}» supera lo spazio disponibile.")


def draw_lines(canvas, lines, fonts, pitch, center, top, colors):
    ink = Image.new("RGBA", SIZE)
    draw = ImageDraw.Draw(ink)
    ascent = max(font.getmetrics()[0] for font in fonts.values())
    cap_height = max(-font.getbbox("H", anchor="ls")[1] for font in fonts.values())
    baseline = top + min(ascent, cap_height + max(0, (pitch - cap_height) // 3))
    for runs, width in lines:
        x = center - width / 2
        for value, style in runs:
            font = fonts[style]
            draw.text((x, baseline), value, fill=colors[style], font=font, anchor="ls")
            x += font.getlength(value)
        baseline += pitch

    alpha = ink.getchannel("A").filter(ImageFilter.GaussianBlur(3))
    shadow = Image.new("RGBA", SIZE, BLACK)
    shadow.putalpha(alpha.point(lambda opacity: opacity * 55 // 100))
    canvas.alpha_composite(shadow, (2, 3))
    canvas.alpha_composite(ink)


def highlighted_runs(text, highlights):
    if isinstance(highlights, str):
        highlights = [highlights] if highlights else []
    spans = []
    for value in highlights:
        start = text.find(value)
        if not value or start < 0:
            raise ValueError(f"Il passaggio «{value}» deve comparire alla lettera nel testo.")
        spans.append((start, start + len(value)))
    runs, cursor = [], 0
    for start, end in sorted(spans):
        if start < cursor:
            raise ValueError("Le evidenziazioni devono essere distinte.")
        runs.extend([(text[cursor:start], "regular"), (text[start:end], "bold")])
        cursor = end
    runs.append((text[cursor:], "regular"))
    return runs


def draw_name(canvas, name, center, top, width, size):
    for size in range(size, 25, -1):
        font = ImageFont.truetype(str(ASSETS / POPPINS), size)
        left, upper, right, lower = font.getbbox(name, anchor="ls")
        if right - left + 22 <= width:
            break
    else:
        raise ValueError("Il nome è troppo lungo per la targhetta.")
    box_width = right - left + 22
    box_height = lower - upper + 28
    x = round(center - box_width / 2)
    draw = ImageDraw.Draw(canvas)
    draw.rectangle((x, top, x + box_width, top + box_height), fill=WHITE)
    draw.text((x + 11 - left, top + 14 - upper), name, anchor="ls", fill=BLACK, font=font)


def luminance_table():
    return tuple(((v / 255 + 0.055) / 1.055) ** 2.4 if v > 10 else v / 3294.6 for v in range(256))


LINEAR = luminance_table()


def luminance(pixel):
    r, g, b = pixel[:3]
    return 0.2126 * LINEAR[r] + 0.7152 * LINEAR[g] + 0.0722 * LINEAR[b]


def draw_logo(canvas, paths, top, size):
    candidates = []
    for path in paths:
        logo = open_image(path, "RGBA")
        bounds = logo.getchannel("A").getbbox()
        if bounds is None:
            raise ValueError(f"Il logo {Path(path).name} è interamente trasparente.")
        logo = ImageOps.contain(logo.crop(bounds), size, Image.Resampling.LANCZOS)
        position = ((SIZE[0] - logo.width) // 2, top + (size[1] - logo.height) // 2)
        x, y = position
        background = canvas.crop((x, y, x + logo.width, y + logo.height))
        comparisons = [(luminance(fg), luminance(bg)) for fg, bg in zip(logo.getdata(), background.getdata()) if fg[3] >= 128]
        if not comparisons:
            raise ValueError(f"Il logo {Path(path).name} non contiene pixel sufficientemente opachi.")
        ratios = sorted((max(a, b) + 0.05) / (min(a, b) + 0.05) for a, b in comparisons)
        candidates.append((ratios[len(ratios) // 10], logo, position, comparisons))

    score, logo, position, comparisons = max(candidates, key=lambda candidate: candidate[0])
    if score < 3:
        x, y = position
        average_ink = sum(a for a, _ in comparisons) / len(comparisons)
        backing = BLACK if (average_ink + 0.05) / 0.05 >= 1.05 / (average_ink + 0.05) else WHITE
        mask = Image.new("L", SIZE)
        ImageDraw.Draw(mask).rounded_rectangle(
            (x - 22, y - 16, x + logo.width + 21, y + logo.height + 15), radius=12, fill=255
        )
        canvas.paste(backing, (0, 0, *SIZE), mask.filter(ImageFilter.GaussianBlur(5)))
    canvas.alpha_composite(logo, position)


def draw_press(canvas, brief, headline, accent, body, name, header):
    width = 890
    top = 139 if header else 98
    colors = {"regular": WHITE, "bold": YELLOW}
    blocks = [highlighted_runs(headline, brief.get("headline_highlight", []))]
    if accent:
        blocks.append([(accent, "bold")])
    lines, fonts, pitch = layout_blocks(
        blocks, SERIF, width, 314 if body else 464, range(94, 55, -1), 1.03, "titolo"
    )
    draw_lines(canvas, lines, fonts, pitch, 540, top, colors)
    bottom = top + len(lines) * pitch
    if body:
        top = bottom + 8
        lines, fonts, pitch = layout_blocks(
            [highlighted_runs(body, brief.get("highlight", ""))], SERIF,
            width, 610 - top, range(76, 43, -1), 1.0, "testo inferiore"
        )
        draw_lines(canvas, lines, fonts, pitch, 540, top, colors)
        bottom = top + len(lines) * pitch
    if name:
        draw_name(canvas, name, 540, bottom + 40, width, 48)


def draw_cta(canvas, cta):
    lines, fonts, pitch = layout_blocks(
        [[(cta, "white")]], {"white": POPPINS}, 830, 122, range(50, 35, -1), 1.12, "invito alla lettura"
    )
    draw_lines(canvas, lines, fonts, pitch, 540, 1296 - len(lines) * pitch, {"white": WHITE})


def shade_statement(canvas, bands):
    rows = Image.new("L", (1, SIZE[1]))
    for y in range(SIZE[1]):
        distance = min(max(top - y, y - bottom, 0) for top, bottom in bands)
        rows.putpixel((0, y), round(92 + 96 * max(0, 1 - distance / 140)))
    canvas.paste(BLACK, (0, 0, *SIZE), rows.resize(SIZE))


def render_statement(brief, headline, accent, body, name, cta, header):
    photo = brief.get("background")
    color = brief.get("background_color")
    if photo and color:
        raise ValueError("Per lo statement scegli una foto oppure un colore di sfondo.")
    if brief.get("portrait"):
        raise ValueError("Per lo statement con un ritratto, includilo nella foto di sfondo.")
    if photo:
        canvas = ImageOps.fit(
            open_image(photo, "RGB"), SIZE, Image.Resampling.LANCZOS,
            centering=tuple(brief.get("background_focus", (0.5, 0.5))),
        ).convert("RGBA")
    else:
        color = color or "#161616"
        rgb = ImageColor.getrgb(color)
        if len(rgb) != 3 or (luminance(ImageColor.getrgb(YELLOW)) + 0.05) / (luminance(rgb) + 0.05) < 4.5:
            raise ValueError("Scegli una tinta piena scura che dia contrasto al bianco e al giallo.")
        canvas = Image.new("RGBA", SIZE, color)

    source = brief.get("source_text", "").strip()
    blocks = []
    bands = [(1350, 1395)]
    if header:
        bands.append((47, 120))
    top = 184 if header else 132
    if source:
        quote = layout_blocks(
            [[(source, "regular")]], SERIF, 910, 250, range(69, 41, -1), 1.03, "richiamo alla fonte"
        )
        blocks.append((quote, top))
        end = top + len(quote[0]) * quote[2]
        bands.append((top, end))
        top = end + 76

    bottom = 1154 if cta else 1266
    context = None
    context_height = 0
    if body:
        context = layout_blocks(
            [highlighted_runs(body, brief.get("highlight", ""))],
            SANS, 886, 220, range(51, 34, -1), 1.12, "contesto",
        )
        context_height = len(context[0]) * context[2] + 38
    name_height = 98 if name else 0
    title_height = min(462, bottom - top - context_height - name_height)

    title_runs = highlighted_runs(headline, brief.get("headline_highlight", []))
    if accent:
        minimum_title, _, minimum_pitch = layout_blocks(
            [title_runs], SANS, 944, title_height, [44], 1.03, "tesi"
        )
        emphasis_budget = min(242, title_height - len(minimum_title) * minimum_pitch)
        emphasis = layout_blocks(
            [[(accent, "bold")]], SANS, 944, emphasis_budget,
            range(112, 55, -1), 0.98, "verdetto",
        )
        emphasis_height = len(emphasis[0]) * emphasis[2]
    else:
        emphasis = None
        emphasis_height = 0
    title = layout_blocks(
        [title_runs], SANS, 944, title_height - emphasis_height,
        range(76 if accent else 112, 43 if accent else 53, -1), 1.03, "tesi",
    )
    stack_height = len(title[0]) * title[2] + emphasis_height + context_height + name_height
    center = 810 if source else 658
    y = max(top, min(center - stack_height // 2, bottom - stack_height))
    stack_top = y
    blocks.append((title, y))
    y += len(title[0]) * title[2]
    if emphasis:
        blocks.append((emphasis, y))
        y += emphasis_height
    if context:
        blocks.append((context, y + 38))
        y += context_height
    bands.append((stack_top, y + name_height))
    if cta:
        bands.append((1170, 1305))
    if photo:
        shade_statement(canvas, bands)
    for (lines, fonts, pitch), block_top in blocks:
        draw_lines(canvas, lines, fonts, pitch, 540, block_top, TEXT_COLORS)
    if name:
        draw_name(canvas, name, 540, y + 22, 886, 40)
    return canvas


def finish_card(canvas, publisher, publisher_logos, cta):
    if publisher_logos:
        draw_logo(canvas, publisher_logos, 50, (244, 64))
    elif publisher:
        lines, fonts, pitch = layout_blocks(
            [[(publisher, "white")]], {"white": POPPINS}, 620, 64, range(34, 21, -1), 0.95, "testata"
        )
        draw_lines(canvas, lines, fonts, pitch, 540, 65, {"white": WHITE})
    if cta:
        draw_cta(canvas, cta)
    draw_logo(canvas, [ASSETS / "ora-white.png", ASSETS / "ora-black.png"], 1334, (220, 68))
    return canvas.convert("RGB")


def render(brief):
    headline = brief["headline"].strip()
    if not headline:
        raise ValueError("Il titolo è obbligatorio.")
    accent = brief.get("accent", "").strip()
    body = brief.get("body", "").strip()
    highlight = brief.get("highlight", "")
    name = brief.get("name", "").strip().upper()
    cta = brief.get("cta", "").strip()
    publisher = brief.get("publisher", "").strip()
    publisher_logos = brief.get("publisher_logos", [])
    layout = brief.get("layout", "landscape")
    header = bool(publisher_logos or publisher)
    if layout == "statement":
        canvas = render_statement(brief, headline, accent, body, name, cta, header)
        return finish_card(canvas, publisher, publisher_logos, cta)
    if layout not in {"portrait", "landscape", "press"}:
        raise ValueError("layout deve essere portrait, landscape, press o statement.")
    portrait = brief.get("portrait")
    if portrait and layout == "landscape":
        raise ValueError("Usa layout portrait o press per inserire il ritratto separato.")
    with_face = layout == "portrait"
    press = layout == "press"

    canvas = ImageOps.fit(
        open_image(brief["background"], "RGB"),
        SIZE,
        Image.Resampling.LANCZOS,
        centering=tuple(brief.get("background_focus", (0.5, 0.5))),
    ).convert("RGBA")
    if press:
        apply_shade(canvas, [(0, 247), (115, 215), (420, 154), (610, 114), (735, 0), (1439, 0)])
    else:
        apply_shade(canvas, [(0, 175), (110, 153), (460, 120), (610, 18), (1439, 0)])
    if body and not press:
        if with_face:
            apply_shade(canvas, [(0, 0), (540, 0), (725, 126), (1170, 162), (1439, 128)], left_only=True)
        else:
            apply_shade(canvas, [(0, 0), (490, 0), (735, 124), (1150, 156), (1439, 114)])
    if portrait:
        default_box = (120, 700, 960, 1440) if press else (191, 548, 1105, 1440)
        subject_layer(canvas, portrait, brief.get("portrait_box", default_box), centered=press)
    if cta:
        apply_shade(canvas, [(0, 0), (1070, 0), (1190, 140), (1300, 165), (1439, 108)])

    if press:
        draw_press(canvas, brief, headline, accent, body, name, header)
    else:
        draw_legacy(canvas, headline.upper(), accent.upper(), body, highlight, name, with_face, header, cta)

    return finish_card(canvas, publisher, publisher_logos, cta)


def draw_legacy(canvas, headline, accent, body, highlight, name, with_face, header, cta):
    headline_blocks = [[(headline, "white")]]
    if accent:
        headline_blocks.append([(accent, "yellow")])
    lines, fonts, pitch = layout_blocks(
        headline_blocks, {"white": POPPINS, "yellow": POPPINS}, 930, 460, range(97, 61, -1), 0.92, "titolo"
    )
    title_top = 139 if header else 98
    draw_lines(canvas, lines, fonts, pitch, 540, title_top, {"white": WHITE, "yellow": YELLOW})
    title_bottom = title_top + pitch * len(lines)

    center, width = (305, 494) if with_face else (540, 814)
    body_top = max(674, title_bottom + 56)
    body_bottom = body_top
    if body:
        runs = highlighted_runs(body, highlight)
        end = 1038 if cta else 1096
        if not name:
            end += 99
        lines, fonts, pitch = layout_blocks(
            [runs], SERIF, width, end - body_top, range(66, 37, -1), 1.0, "testo inferiore"
        )
        draw_lines(canvas, lines, fonts, pitch, center, body_top, {"regular": WHITE, "bold": YELLOW})
        body_bottom = body_top + len(lines) * pitch

    if name:
        minimum_top = 1060 if cta else 1118
        top = max(minimum_top, body_bottom + 22) if body else 1056
        draw_name(canvas, name, center, top, width, 48)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        image = render(json.loads(args.brief.read_text(encoding="utf-8")))
        with args.output.open("xb") as target:
            image.save(target, format="PNG", optimize=True)
    except (KeyError, ValueError, OSError) as error:
        parser.exit(1, f"Card non creata: {error}\n")
