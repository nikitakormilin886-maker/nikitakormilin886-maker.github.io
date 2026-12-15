"""Общие куски оформления для баннеров: палитра, шрифты, свечение, иконки.

Всё рисуется в двойном разрешении и уменьшается — так текст и скругления
получаются гладкими. Координаты и размеры в функциях задаются в «дизайнерских»
пикселях итоговой картинки.

Используется в `make_promo_banner.py` и `make_story_banner.py`.
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

S = 2  # коэффициент отрисовки

BG = (5, 7, 14)
WHITE = (233, 243, 255)
LIME = (34, 211, 238)
VIOLET = (168, 85, 247)
MUTED = (147, 167, 196)
CARD_TEXT = (195, 212, 234)
CARD_LINE = (255, 255, 255)
INK = (3, 18, 26)

FONTS = Path("C:/Windows/Fonts")


def px(value: float) -> int:
    return int(round(value * S))


def font(name: str, size: float) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONTS / name), px(size))


def tracked(
    draw: ImageDraw.ImageDraw,
    xy: tuple[float, float],
    text: str,
    fnt: ImageFont.FreeTypeFont,
    fill: tuple[int, int, int, int],
    tracking: float,
) -> float:
    """Текст с межбуквенным интервалом (аналог letter-spacing в CSS)."""
    x, baseline = px(xy[0]), px(xy[1])
    step = px(tracking)
    for char in text:
        draw.text((x, baseline), char, font=fnt, fill=fill, anchor="ls")
        x += draw.textlength(char, font=fnt) + step
    return x / S


def text_width(draw: ImageDraw.ImageDraw, text: str, fnt: ImageFont.FreeTypeFont) -> float:
    """Ширина строки в дизайнерских пикселях."""
    return draw.textlength(text, font=fnt) / S


def fit_font(
    draw: ImageDraw.ImageDraw,
    text: str,
    max_width: float,
    max_size: float,
    name: str = "segoeuib.ttf",
    min_size: float = 12,
) -> ImageFont.FreeTypeFont:
    """Наибольший размер шрифта, при котором строка влезает в max_width."""
    size = max_size
    while size > min_size:
        fnt = font(name, size)
        if text_width(draw, text, fnt) <= max_width:
            return fnt
        size -= 1
    return font(name, min_size)


def glow_mask(
    size: tuple[int, int],
    center: tuple[float, float],
    radius: tuple[float, float],
    strength: float,
) -> Image.Image:
    """Мягкое эллиптическое свечение: 255 в центре, плавно 0 к границе.

    Считаем на сетке 1/6 разрешения и растягиваем — на глаз не отличить от
    попиксельного расчёта, но в сотни раз быстрее.
    """
    step = 6
    small = (max(2, size[0] // step), max(2, size[1] // step))
    cx, cy = center[0] / step, center[1] / step
    rx, ry = radius[0] / step, radius[1] / step

    mask = Image.new("L", small, 0)
    pixels = mask.load()
    for y in range(small[1]):
        dy = (y + 0.5 - cy) / ry
        for x in range(small[0]):
            dx = (x + 0.5 - cx) / rx
            distance = (dx * dx + dy * dy) ** 0.5
            if distance < 1:
                pixels[x, y] = int(255 * strength * (1 - distance) ** 2)
    return mask.resize(size, Image.LANCZOS)


def add_glows(
    base: Image.Image,
    glows: tuple[tuple[float, float, tuple[float, float], float], ...],
    color: tuple[int, int, int] = LIME,
) -> Image.Image:
    """Накладывает несколько мягких пятен света на фон."""
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    for cx, cy, radius, strength in glows:
        mask = glow_mask(
            base.size,
            (cx * S, cy * S),
            (radius[0] * S, radius[1] * S),
            strength,
        )
        layer.paste(color + (255,), (0, 0), mask)
    return Image.alpha_composite(base.convert("RGBA"), layer).convert("RGB")


def add_grid(
    base: Image.Image,
    step: float = 56,
    alpha: int = 14,
    color: tuple[int, int, int] = (125, 200, 255),
) -> Image.Image:
    """Тонкая неоновая сетка поверх фона — как на сайте."""
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    gap = px(step)
    w, h = base.size
    for x in range(0, w, gap):
        d.line([(x, 0), (x, h)], fill=color + (alpha,), width=px(1))
    for y in range(0, h, gap):
        d.line([(0, y), (w, y)], fill=color + (alpha,), width=px(1))
    return Image.alpha_composite(base.convert("RGBA"), layer).convert("RGB")


# ------------------------------------------------------------------ иконки
# Каждая иконка нарисована в сетке 28×28 и масштабируется параметром size.


def _scaled(x: float, y: float, size: float):
    k = size / 28

    def sx(v: float) -> int:
        return px(x + v * k)

    def sy(v: float) -> int:
        return px(y + v * k)

    return sx, sy, k


def icon_globe(d: ImageDraw.ImageDraw, x: float, y: float, color, stroke: float = 1.8,
               size: float = 28) -> None:
    sx, sy, k = _scaled(x, y, size)
    w = px(stroke * k)
    d.ellipse([sx(0), sy(0), sx(28), sy(28)], outline=color, width=w)
    d.ellipse([sx(9.5), sy(0), sx(18.5), sy(28)], outline=color, width=w)
    d.line([sx(0), sy(14), sx(28), sy(14)], fill=color, width=w)


def icon_bot(d: ImageDraw.ImageDraw, x: float, y: float, color, stroke: float = 1.8,
             size: float = 28) -> None:
    sx, sy, k = _scaled(x, y, size)
    w = px(stroke * k)
    d.line([sx(14), sy(6), sx(14), sy(1.5)], fill=color, width=w)
    d.ellipse([sx(12.2), sy(-0.5), sx(15.8), sy(3.1)], fill=color)
    d.rounded_rectangle([sx(3), sy(6), sx(25), sy(27)], radius=px(6 * k), outline=color, width=w)
    d.ellipse([sx(9), sy(13), sx(12), sy(16)], fill=color)
    d.ellipse([sx(16), sy(13), sx(19), sy(16)], fill=color)
    d.line([sx(10), sy(20.5), sx(18), sy(20.5)], fill=color, width=w)


def icon_gamepad(d: ImageDraw.ImageDraw, x: float, y: float, color, stroke: float = 1.8,
                 size: float = 28) -> None:
    sx, sy, k = _scaled(x, y, size)
    w = px(stroke * k)
    d.rounded_rectangle([sx(0), sy(7), sx(28), sy(22)], radius=px(7.5 * k), outline=color, width=w)
    d.line([sx(4.5), sy(14.5), sx(11.5), sy(14.5)], fill=color, width=w)
    d.line([sx(8), sy(11), sx(8), sy(18)], fill=color, width=w)
    d.ellipse([sx(18.5), sy(11.5), sx(21.5), sy(14.5)], fill=color)
    d.ellipse([sx(22.5), sy(15.5), sx(25.5), sy(18.5)], fill=color)


def icon_window(d: ImageDraw.ImageDraw, x: float, y: float, color, stroke: float = 1.8,
                size: float = 28) -> None:
    sx, sy, k = _scaled(x, y, size)
    w = px(stroke * k)
    d.rounded_rectangle([sx(2), sy(2), sx(26), sy(26)], radius=px(4 * k), outline=color, width=w)
    d.line([sx(2), sy(9), sx(26), sy(9)], fill=color, width=w)
    d.rectangle([sx(6.5), sy(13), sx(12), sy(18)], outline=color, width=w)
    d.rectangle([sx(15.5), sy(13), sx(21), sy(18)], outline=color, width=w)
    d.line([sx(6.5), sy(21.5), sx(21), sy(21.5)], fill=color, width=w)


def icon_desktop(d: ImageDraw.ImageDraw, x: float, y: float, color, stroke: float = 1.8,
                 size: float = 28) -> None:
    sx, sy, k = _scaled(x, y, size)
    w = px(stroke * k)
    d.rounded_rectangle([sx(1), sy(3), sx(27), sy(20)], radius=px(3.5 * k), outline=color, width=w)
    d.line([sx(5.5), sy(10), sx(13), sy(10)], fill=color, width=w)
    d.line([sx(5.5), sy(14), sx(17), sy(14)], fill=color, width=w)
    d.line([sx(14), sy(20), sx(14), sy(24.5)], fill=color, width=w)
    d.line([sx(9), sy(25.5), sx(19), sy(25.5)], fill=color, width=w)


def tile(
    d: ImageDraw.ImageDraw,
    x: float,
    y: float,
    size: float,
    radius: float = 24,
    fill: tuple[int, int, int, int] = (255, 255, 255, 12),
    outline: tuple[int, int, int, int] = (255, 255, 255, 34),
) -> None:
    """Скруглённая плитка под иконку."""
    d.rounded_rectangle(
        [px(x), px(y), px(x + size), px(y + size)],
        radius=px(radius),
        fill=fill,
        outline=outline,
        width=px(1),
    )
