"""An extra number line opens like a folding chalkboard."""

from math import cos, sin, tau

from .drawing import backdrop, mix, oval, smooth, specks


def geometry(phase):
    angle = 1.04 * smooth((phase - .10) / .25) * smooth((.94 - phase) / .18)
    return 40 * cos(angle), -40 * sin(angle)


def draw(phase):
    image, pen = backdrop((29, 21, 46), (49, 32, 71))
    pen.rounded_rectangle((16, 13, 432, 239), radius=9, fill=(36, 27, 55),
                          outline=(111, 82, 141), width=2)
    for x in range(40, 430, 16):
        pen.line((x, 22, x, 232), fill=(54, 41, 76))
    for y in range(24, 231, 16):
        pen.line((26, y, 422, y), fill=(54, 41, 76))
    for u, v, size, tone, _ in specks(237, 410):
        x, y = 22 + 405 * u, 20 + 211 * v
        pen.line((x, y, x + size * 4, y - size), fill=mix((63, 46, 84), (140, 110, 169), tone))

    cx, cy, step = 200, 171, 45
    pen.line((48, cy, 403, cy), fill=(162, 178, 224), width=2)
    for x in (45, 405):
        direction = 1 if x < cx else -1
        pen.line([(x + direction * 12, cy - 6), (x, cy), (x + direction * 12, cy + 6)],
                 fill=(163, 199, 238), width=2)
    for i in range(-3, 5):
        x = cx + i * step
        pen.line((x, cy - 4, x, cy + 5), fill=(170, 197, 231), width=2)
    dx, dy = geometry(phase)
    tip = cx + 3.4 * dx, cy + 3.4 * dy
    rose = (242, 168, 236)
    pen.line(((cx, cy), tip), fill=mix((87, 58, 120), rose, abs(dy) / 35), width=3)
    for i in range(1, 4):
        x, y = cx + i * dx, cy + i * dy
        pen.ellipse(oval(x, y, 6.5, 6.5), fill=(112, 69, 137), outline=rose, width=2)
        if abs(dy) > 12:
            for j in range(1, 6):
                f = j / 6
                pen.line((x, y + (cy - y) * f, x, y + (cy - y) * f + 2),
                         fill=(145, 102, 171), width=2)
    travel = (phase * 2) % 1
    if abs(dy) > 17:
        x = cx + (1 + 2 * travel) * dx
        y = cy + (1 + 2 * travel) * dy
        for radius in (13, 9, 5):
            pen.ellipse(oval(x, y, radius, radius),
                        outline=mix((136, 78, 159), (255, 210, 250), 1 - radius / 15), width=2)
    return image


def captions(phase):
    captions = [(224, 43, "DEPARTMENT OF UNNECESSARY MATH", (219, 194, 242)),
                (224, 222, "IT COMMUTES SIDEWAYS" if .4 < phase < .81 else "A THIRD KIND OF NUMBER",
                 (240, 169, 237))]
    captions.extend((200 + i * 45, 188, str(i), (168, 195, 237)) for i in range(-3, 5))
    dx, dy = geometry(phase)
    if abs(dy) > 11:
        captions.extend((214 + i * dx, 164 + i * dy, f"|{i}", (254, 185, 241)) for i in range(1, 4))
    return captions
