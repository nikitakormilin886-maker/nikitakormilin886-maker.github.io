"""Собирает рекламный баннер 1200×630 для сайта.

Направления: сайты, боты, игры, веб-приложения. Стиль тот же, что у сайта:
тёмный фон, лаймовый акцент, Segoe UI.

Запуск:

    python tools/make_promo_banner.py

Результат: assets/promo-banner.png
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw

from brand import (
    BG,
    CARD_LINE,
    CARD_TEXT,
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
    tracked,
)

W, H = 1200, 630

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "promo-banner.png"


def main() -> None:
    base = Image.new("RGB", (W * S, H * S), BG)

    # Два мягких свечения: сверху слева и снизу справа.
    base = add_glows(
        base,
        (
            (180, -40, (760, 620), 0.22),
            (1160, 660, (620, 480), 0.12),
        ),
    )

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
    draw.text((px(78), px(222)), "Сайты, боты, игры,", font=font("segoeuib.ttf", 74),
              fill=WHITE + (255,), anchor="ls")
    draw.text((px(78), px(310)), "десктоп и веб. Работают.", font=font("segoeuib.ttf", 74),
              fill=LIME + (255,), anchor="ls")

    # Подзаголовок.
    draw.text(
        (px(80), px(362)),
        "Делаем быстро: прототип, запуск под ключ и поддержка после сдачи.",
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
        ("Десктоп", "программы для ПК", icon_desktop),
    ]
    x0, y0, height, gap = 80, 404, 152, 16
    width = (1040 - gap * (len(cards) - 1)) / len(cards)
    for index, (title, subtitle, icon) in enumerate(cards):
        x = x0 + index * (width + gap)
        draw.rounded_rectangle(
            [px(x), px(y0), px(x + width), px(y0 + height)],
            radius=px(16),
            fill=(255, 255, 255, 12),
            outline=CARD_LINE + (28,),
            width=px(1),
        )
        icon(draw, x + 20, y0 + 22, LIME + (255,), 1.8)
        draw.text((px(x + 20), px(y0 + 92)), title, font=font("seguisb.ttf", 18),
                  fill=WHITE + (255,), anchor="ls")
        draw.text((px(x + 20), px(y0 + 120)), subtitle, font=font("segoeui.ttf", 13),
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
