"""Собирает assets/og-cover.png (1200×630) для превью в Telegram и соцсетях.

SVG рядом (og-cover.svg) остаётся исходником для правок вручную; этот скрипт
рисует ту же композицию в PNG, потому что SVG-превью поддерживают не все клиенты.

Запуск:

    python tools/make_og_cover.py
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
S = 2  # рисуем в двойном размере и уменьшаем — так текст и скругления гладкие

BG = (5, 7, 14)
WHITE = (233, 243, 255)
LIME = (34, 211, 238)
MUTED = (147, 167, 196)
CHIP_TEXT = (195, 212, 234)
FOOTER = (100, 120, 154)

FONTS = Path("C:/Windows/Fonts")
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "og-cover.png"


def px(value: float) -> int:
    return int(round(value * S))


def font(name: str, size: float) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONTS / name), px(size))


def main() -> None:
    base = Image.new("RGB", (W * S, H * S), BG)

    # Мягкое циановое свечение сверху: радиальный градиент с центром над верхней кромкой.
    radius = 900 * S
    glow = Image.radial_gradient("L").resize((radius * 2, radius * 2), Image.LANCZOS)
    glow = glow.point(lambda v: int((255 - v) * 0.22))
    mask = Image.new("L", base.size, 0)
    mask.paste(glow, (W * S // 2 - radius, -radius))
    base.paste(Image.new("RGB", base.size, LIME), (0, 0), mask)

    # Фиолетовое свечение справа — второй неон темы.
    radius2 = 700 * S
    glow2 = Image.radial_gradient("L").resize((radius2 * 2, radius2 * 2), Image.LANCZOS)
    glow2 = glow2.point(lambda v: int((255 - v) * 0.18))
    mask2 = Image.new("L", base.size, 0)
    mask2.paste(glow2, (W * S - radius2, -radius2 // 2))
    base.paste(Image.new("RGB", base.size, (168, 85, 247)), (0, 0), mask2)

    # Тонкая сетка, как на сайте.
    grid = Image.new("RGBA", base.size, (0, 0, 0, 0))
    gd = ImageDraw.Draw(grid)
    step = px(56)
    for x in range(0, W * S, step):
        gd.line([(x, 0), (x, H * S)], fill=(125, 200, 255, 14), width=px(1))
    for y in range(0, H * S, step):
        gd.line([(0, y), (W * S, y)], fill=(125, 200, 255, 14), width=px(1))
    base = Image.alpha_composite(base.convert("RGBA"), grid).convert("RGB")

    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)

    # Рамка карточки.
    draw.rounded_rectangle(
        [px(72), px(70), px(72 + 1056), px(70 + 490)],
        radius=px(24),
        outline=(255, 255, 255, 31),
        width=px(1),
    )

    # Заголовок.
    draw.text((px(112), px(190)), "Сайты, боты, игры,", font=font("segoeuib.ttf", 72),
              fill=WHITE + (255,), anchor="ls")
    draw.text((px(112), px(272)), "десктоп и веб-приложения,", font=font("segoeuib.ttf", 72),
              fill=WHITE + (255,), anchor="ls")
    draw.text((px(112), px(354)), "которые работают.", font=font("segoeuib.ttf", 72),
              fill=LIME + (255,), anchor="ls")

    # Подзаголовок.
    draw.text((px(112), px(397)), "Telegram · MAX · игры · Python",
              font=font("segoeui.ttf", 26), fill=MUTED + (255,), anchor="ls")

    # Чипы услуг: ширина подстраивается под текст.
    chip_font = font("segoeui.ttf", 17)
    x = 112
    for label in ("Сайты", "Боты", "Игры", "Веб-приложения", "Десктоп"):
        width = draw.textlength(label, font=chip_font) / S + 48
        draw.rounded_rectangle(
            [px(x), px(431), px(x + width), px(431 + 42)],
            radius=px(21),
            fill=(255, 255, 255, 13),
            outline=(255, 255, 255, 36),
            width=px(1),
        )
        draw.text(
            (px(x + width / 2), px(458)),
            label,
            font=chip_font,
            fill=CHIP_TEXT + (255,),
            anchor="ms",
        )
        x += width + 14

    # Подпись и слоган.
    draw.text((px(112), px(545)), "NIL", font=font("segoeui.ttf", 22),
              fill=WHITE + (255,), anchor="ls")
    draw.text((px(1088), px(545)), "делаем быстро · запуск под ключ",
              font=font("segoeui.ttf", 18), fill=FOOTER + (255,), anchor="rs")

    image = Image.alpha_composite(base.convert("RGBA"), layer)
    image = image.resize((W, H), Image.LANCZOS).convert("RGB")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    image.save(OUT, "PNG", optimize=True)
    print(f"OK: {OUT} ({OUT.stat().st_size // 1024} KB, {W}x{H})")


if __name__ == "__main__":
    main()
