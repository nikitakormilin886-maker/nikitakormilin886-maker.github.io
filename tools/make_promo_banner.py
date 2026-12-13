"""Собирает рекламный баннер 1200×630 для сайта.

Направления: сайты, боты, игры, веб-приложения. Стиль тот же, что у сайта:
тёмный фон, лаймовый акцент, Segoe UI.

Запуск:

    python tools/make_promo_banner.py

Результат: assets/promo-banner.png
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
S = 2  # рисуем в 2× и уменьшаем — гладкий текст и иконки

BG = (10, 11, 13)
WHITE = (243, 243, 239)
LIME = (201, 242, 107)
MUTED = (155, 160, 167)
CARD_TEXT = (198, 202, 208)
CARD_LINE = (255, 255, 255)
INK = (16, 18, 12)

FONTS = Path("C:/Windows/Fonts")
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "promo-banner.png"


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
    x, baseline = px(xy[0]), px(xy[1])
    step = px(tracking)
    for char in text:
        draw.text((x, baseline), char, font=fnt, fill=fill, anchor="ls")
        x += draw.textlength(char, font=fnt) + step
    return x / S


# ------------------------------------------------------------------ иконки


def icon_globe(d: ImageDraw.ImageDraw, x: float, y: float, color, w: float) -> None:
    d.ellipse([px(x), px(y), px(x + 28), px(y + 28)], outline=color, width=px(w))
    d.ellipse([px(x + 9.5), px(y), px(x + 18.5), px(y + 28)], outline=color, width=px(w))
    d.line([px(x), px(y + 14), px(x + 28), px(y + 14)], fill=color, width=px(w))


def icon_bot(d: ImageDraw.ImageDraw, x: float, y: float, color, w: float) -> None:
    d.line([px(x + 14), px(y + 6), px(x + 14), px(y + 1.5)], fill=color, width=px(w))
    d.ellipse([px(x + 12.2), px(y - 0.5), px(x + 15.8), px(y + 3.1)], fill=color)
    d.rounded_rectangle(
        [px(x + 3), px(y + 6), px(x + 25), px(y + 27)],
        radius=px(6),
        outline=color,
        width=px(w),
    )
    d.ellipse([px(x + 9), px(y + 13), px(x + 12), px(y + 16)], fill=color)
    d.ellipse([px(x + 16), px(y + 13), px(x + 19), px(y + 16)], fill=color)
    d.line([px(x + 10), px(y + 20.5), px(x + 18), px(y + 20.5)], fill=color, width=px(w))


def icon_gamepad(d: ImageDraw.ImageDraw, x: float, y: float, color, w: float) -> None:
    d.rounded_rectangle(
        [px(x), px(y + 7), px(x + 28), px(y + 22)],
        radius=px(7.5),
        outline=color,
        width=px(w),
    )
    d.line([px(x + 4.5), px(y + 14.5), px(x + 11.5), px(y + 14.5)], fill=color, width=px(w))
    d.line([px(x + 8), px(y + 11), px(x + 8), px(y + 18)], fill=color, width=px(w))
    d.ellipse([px(x + 18.5), px(y + 11.5), px(x + 21.5), px(y + 14.5)], fill=color)
    d.ellipse([px(x + 22.5), px(y + 15.5), px(x + 25.5), px(y + 18.5)], fill=color)


def icon_window(d: ImageDraw.ImageDraw, x: float, y: float, color, w: float) -> None:
    d.rounded_rectangle(
        [px(x + 2), px(y + 2), px(x + 26), px(y + 26)],
        radius=px(4),
        outline=color,
        width=px(w),
    )
    d.line([px(x + 2), px(y + 9), px(x + 26), px(y + 9)], fill=color, width=px(w))
    d.rectangle([px(x + 6.5), px(y + 13), px(x + 12), px(y + 18)], outline=color, width=px(w))
    d.rectangle([px(x + 15.5), px(y + 13), px(x + 21), px(y + 18)], outline=color, width=px(w))
    d.line([px(x + 6.5), px(y + 21.5), px(x + 21), px(y + 21.5)], fill=color, width=px(w))


# ------------------------------------------------------------------ сборка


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
                falloff = (1 - distance) ** 2
                pixels[x, y] = int(255 * strength * falloff)
    return mask.resize(size, Image.LANCZOS)


def main() -> None:
    base = Image.new("RGB", (W * S, H * S), BG)

    # Два мягких свечения: сверху слева и снизу справа.
    glow_layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    for cx, cy, radius, strength in (
        (180, -40, (760, 620), 0.22),
        (1160, 660, (620, 480), 0.12),
    ):
        mask = glow_mask(base.size, (cx * S, cy * S), (radius[0] * S, radius[1] * S), strength)
        glow_layer.paste(LIME + (255,), (0, 0), mask)
    base = Image.alpha_composite(base.convert("RGBA"), glow_layer).convert("RGB")

    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)

    # Кикер.
    draw.ellipse([px(80), px(95), px(88), px(103)], fill=LIME)
    tracked(draw, (102, 106), "РАЗРАБОТКА ПОД КЛЮЧ", font("seguisb.ttf", 15),
            MUTED + (255,), 3.2)

    # CTA-кнопка справа сверху.
    draw.rounded_rectangle(
        [px(918), px(72), px(1120), px(118)],
        radius=px(23),
        fill=LIME,
    )
    draw.text((px(1019), px(100)), "Обсудить проект", font=font("seguisb.ttf", 16),
              fill=INK + (255,), anchor="ms")

    # Заголовок.
    draw.text((px(78), px(222)), "Сайты, боты, игры", font=font("segoeuib.ttf", 74),
              fill=WHITE + (255,), anchor="ls")
    draw.text((px(78), px(310)), "и веб-приложения", font=font("segoeuib.ttf", 74),
              fill=LIME + (255,), anchor="ls")

    # Подзаголовок.
    draw.text(
        (px(80), px(362)),
        "Прототип за 3 дня, запуск под ключ и поддержка после сдачи.",
        font=font("segoeui.ttf", 23),
        fill=MUTED + (255,),
        anchor="ls",
    )

    # Карточки направлений.
    cards = [
        ("Сайты", "лендинги и магазины", icon_globe),
        ("Боты", "Telegram и MAX", icon_bot),
        ("Игры", "браузерные и 2D", icon_gamepad),
        ("Веб-приложения", "кабинеты и API", icon_window),
    ]
    x0, y0, width, height, gap = 80, 404, 245, 152, 20
    for index, (title, subtitle, icon) in enumerate(cards):
        x = x0 + index * (width + gap)
        draw.rounded_rectangle(
            [px(x), px(y0), px(x + width), px(y0 + height)],
            radius=px(16),
            fill=(255, 255, 255, 12),
            outline=CARD_LINE + (28,),
            width=px(1),
        )
        icon(draw, x + 22, y0 + 22, LIME + (255,), 1.8)
        draw.text((px(x + 22), px(y0 + 92)), title, font=font("seguisb.ttf", 21),
                  fill=WHITE + (255,), anchor="ls")
        draw.text((px(x + 22), px(y0 + 120)), subtitle, font=font("segoeui.ttf", 14),
                  fill=CARD_TEXT + (200,), anchor="ls")

    # Подвал.
    draw.text((px(80), px(602)), "Никита Кормилин", font=font("seguisb.ttf", 17),
              fill=WHITE + (255,), anchor="ls")
    name_width = draw.textlength("Никита Кормилин", font=font("seguisb.ttf", 17)) / S
    draw.text((px(80 + name_width + 10), px(602)), "· @Nikitka21",
              font=font("segoeui.ttf", 17), fill=MUTED + (255,), anchor="ls")
    draw.text((px(1120), px(602)), "nikitakormilin886-maker.github.io",
              font=font("segoeui.ttf", 16), fill=MUTED + (255,), anchor="rs")

    image = Image.alpha_composite(base.convert("RGBA"), layer)
    image = image.resize((W, H), Image.LANCZOS).convert("RGB")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    image.save(OUT, "PNG", optimize=True)
    print(f"OK: {OUT} ({OUT.stat().st_size // 1024} KB, {W}x{H})")


if __name__ == "__main__":
    main()
