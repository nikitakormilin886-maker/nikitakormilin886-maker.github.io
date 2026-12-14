"""Собирает вертикальный баннер 1080×1920 для сторис в Telegram.

Композиция держится в «безопасной» зоне: сверху и снизу остаются поля, которые
Telegram перекрывает интерфейсом (аватар, кнопки ответа и реакции).

Запуск:

    python tools/make_story_banner.py

Результат: assets/story-banner.png
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from brand import (
    BG,
    CARD_LINE,
    INK,
    LIME,
    MUTED,
    S,
    WHITE,
    add_glows,
    font,
    icon_bot,
    icon_desktop,
    icon_gamepad,
    icon_globe,
    icon_window,
    px,
    text_width,
    tile,
    tracked,
)

W, H = 1080, 1920

FOOTER = (115, 121, 128)
LABEL = (138, 143, 150)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "story-banner.png"

# Поля макета.
FRAME = (56, 236, 1024, 1684)
LEFT = 120
CONTENT_WIDTH = 840


def headline_font(draw: ImageDraw.ImageDraw, lines: list[str], size: float = 96) -> ImageFont.FreeTypeFont:
    """Один размер для всех строк заголовка — по самой длинной строке."""
    while size > 40:
        fnt = font("segoeuib.ttf", size)
        if all(text_width(draw, line, fnt) <= CONTENT_WIDTH for line in lines):
            return fnt
        size -= 1
    return font("segoeuib.ttf", 40)


def main() -> None:
    base = Image.new("RGB", (W * S, H * S), BG)

    base = add_glows(
        base,
        (
            (250, 40, (780, 700), 0.20),
            (980, 1850, (560, 520), 0.10),
        ),
    )

    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)

    # Рамка карточки.
    draw.rounded_rectangle(
        [px(FRAME[0]), px(FRAME[1]), px(FRAME[2]), px(FRAME[3])],
        radius=px(40),
        outline=CARD_LINE + (26,),
        width=px(1),
    )

    # Бренд.
    draw.ellipse([px(124), px(316), px(138), px(330)], fill=LIME)
    tracked(draw, (156, 330), "NIKITA.DEV", font("seguisb.ttf", 22), MUTED + (255,), 3.8)

    # Заголовок: три строки, последняя — акцентная.
    lines = ["Сайты, боты,", "игры, десктоп", "и веб-приложения"]
    hfont = headline_font(draw, lines)
    baselines = (500, 606, 712)
    for index, line in enumerate(lines):
        color = LIME if index == len(lines) - 1 else WHITE
        draw.text((px(LEFT), px(baselines[index])), line, font=hfont,
                  fill=color + (255,), anchor="ls")

    # Подзаголовок.
    draw.text((px(LEFT), px(786)), "От прототипа до запуска и поддержки",
              font=font("segoeui.ttf", 32), fill=MUTED + (255,), anchor="ls")

    # Иконки направлений.
    side = 108
    gap = 24
    icons = (icon_globe, icon_bot, icon_gamepad, icon_window, icon_desktop)
    start = (W - (side * len(icons) + gap * (len(icons) - 1))) / 2
    for index, icon in enumerate(icons):
        x = start + index * (side + gap)
        tile(draw, x, 850, side, radius=26)
        icon(draw, x + 30, 850 + 30, LIME + (255,), 1.8, size=48)

    # Три слова-обещания, без подписей.
    words = ("быстро", "надёжно", "недорого")
    column = 280
    word_max = 220
    size = 54
    while size > 30 and any(
        text_width(draw, word, font("segoeuib.ttf", size)) > word_max for word in words
    ):
        size -= 1
    wfont = font("segoeuib.ttf", size)
    for index, word in enumerate(words):
        cx = W / 2 + (index - 1) * column
        draw.text((px(cx), px(1112)), word, font=wfont, fill=WHITE + (255,), anchor="ms")
        if index:
            x = cx - column / 2
            draw.line([px(x), px(1072), px(x), px(1152)], fill=(255, 255, 255, 26), width=px(1))
    # Разделитель.
    draw.line([px(LEFT), px(1200), px(LEFT + CONTENT_WIDTH), px(1200)],
              fill=(255, 255, 255, 26), width=px(1))

    # Кнопка.
    button = (260, 1270, 820, 1376)
    draw.rounded_rectangle(
        [px(button[0]), px(button[1]), px(button[2]), px(button[3])],
        radius=px((button[3] - button[1]) / 2),
        fill=LIME,
    )
    draw.text((px(W / 2), px(1326)), "Написать в Telegram",
              font=font("seguisb.ttf", 31), fill=INK + (255,), anchor="ms")

    # Контакты.
    prefix_font = font("segoeui.ttf", 30)
    handle_font = font("seguisb.ttf", 30)
    prefix = "Telegram · "
    prefix_w = text_width(draw, prefix, prefix_font)
    handle_w = text_width(draw, "@Nikitka21", handle_font)
    x = W / 2 - (prefix_w + handle_w) / 2
    draw.text((px(x), px(1445)), prefix, font=prefix_font, fill=MUTED + (255,), anchor="ls")
    draw.text((px(x + prefix_w), px(1445)), "@Nikitka21", font=handle_font,
              fill=WHITE + (255,), anchor="ls")
    draw.text((px(W / 2), px(1560)), "nikitakormilin886-maker.github.io",
              font=font("segoeui.ttf", 25), fill=LABEL + (255,), anchor="ms")

    image = Image.alpha_composite(base.convert("RGBA"), layer)
    image = image.resize((W, H), Image.LANCZOS).convert("RGB")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    image.save(OUT, "PNG", optimize=True)
    print(f"OK: {OUT} ({OUT.stat().st_size // 1024} KB, {W}x{H})")


if __name__ == "__main__":
    main()
