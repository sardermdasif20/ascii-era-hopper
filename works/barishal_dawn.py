"""An imagined sunrise on Barishal's Kirtankhola River."""

from math import cos, exp, sin, tau

from .drawing import H, W, backdrop, mix, oval, polar, specks


def palm(pen, x, y, height, lean, color):
    crown_x, crown_y = x + lean, y - height
    pen.line([(x, y), (x + .4 * lean, y - height * .48), (crown_x, crown_y)],
             fill=color, width=max(2, round(height / 13)))
    for i, angle in enumerate((-2.94, -2.47, -1.92, -1.3, -.75, -.27, .33)):
        reach = height * (.38 + .13 * sin(i * 2.2))
        middle = polar(crown_x, crown_y - 4, reach * .56, angle, .8)
        end = polar(crown_x, crown_y + reach * .27, reach, angle, .75)
        pen.line([(crown_x, crown_y), middle, end], fill=color, width=3)
        for j in range(1, 5):
            u = j / 5
            px = middle[0] + (end[0] - middle[0]) * u
            py = middle[1] + (end[1] - middle[1]) * u
            pen.line((px, py, px + .13 * (end[0] - crown_x), py + reach * (.32 - u * .14)),
                     fill=color, width=2)


def draw(phase):
    light = .81 + .19 * sin(tau * (phase - .23))
    image, pen = backdrop((23, 24, 55), (237, 149, 125))
    cx, cy = 284, 87 + 9 * cos(tau * phase)
    for radius in range(71, 23, -2):
        heat = (1 - (radius - 23) / 75) ** 2 * light
        pen.ellipse(oval(cx, cy, radius * 2.02, radius * .57),
                    fill=mix((95, 55, 79), (247, 158, 111), heat))
    for u, v, length, tone, timing in specks(103, 95):
        x = u * W + 22 * sin(tau * (phase + timing))
        y = 21 + v * 97
        pen.line((x, y, x + 7 + length * 51, y + length * 1.8),
                 fill=mix((99, 60, 98), (241, 161, 130), v * tone), width=1 + int(tone > .7))

    pen.ellipse(oval(cx, cy, 25, 24), fill=(255, 198, 129), outline=(255, 229, 174), width=2)
    for dy in (-9, 5, 14):
        half = (25 ** 2 - dy ** 2) ** .5
        pen.line((cx - half, cy + dy, cx + half, cy + dy), fill=(237, 145, 105), width=2)

    horizon = 124
    for y in range(horizon, H):
        depth = (y - horizon) / (H - horizon)
        water = mix((100, 79, 111), (23, 53, 75), depth)
        pen.line((0, y, W, y), fill=water)
        spread = 25 + 40 * depth + 11 * sin(y * .27 + tau * phase)
        for radius in range(round(spread), 0, -4):
            glint = (1 - radius / spread) ** 2 * light * (.23 + .20 * cos(y * .57 + tau * phase))
            pen.line((cx - radius, y, cx + radius, y), fill=mix(water, (239, 156, 107), glint))
    for u, v, length, tone, current in specks(408, 1550):
        depth = v ** 1.37
        x = u * W + (7 + depth * 20) * sin(tau * phase + current * 9)
        y = horizon + depth * (H - horizon)
        spread = 25 + depth * 63
        glint = exp(-((x - cx) / spread) ** 2) * light * (.21 + .79 * tone)
        color = mix((44, 99, 116), (253, 177, 115), glint)
        pen.line((x, y, x + 1 + length * (6 + depth * 24), y),
                 fill=color, width=1 + int(depth > .65 and tone > .85))

    bank = [(0, 130), (55, 125), (116, 128), (173, 124), (231, 125),
            (278, 122), (326, 124), (391, 119), (448, 120)]
    pen.polygon([*bank, (448, 128), (302, 129), (204, 132), (71, 136), (0, 138)],
                fill=(57, 57, 73))
    for u, v, size, tone, lean in specks(137, 82):
        x = u * W
        y = 129 - x / W * 5 + v * 2
        height = 3 + size * 12
        if 251 < x < 298:
            height *= .42
        pen.ellipse(oval(x, y - height / 2, 2 + size * 3, height / 2),
                    fill=mix((41, 49, 61), (85, 67, 82), tone))
    for x, y, h, lean in ((16, 136, 62, 15), (43, 134, 43, 9), (67, 132, 59, -9),
                           (98, 131, 43, 2), (342, 127, 23, 7), (365, 125, 35, -3),
                           (400, 123, 46, -8), (427, 123, 53, -7), (445, 123, 39, 6)):
        palm(pen, x, y, h, lean, (13, 30, 43))
    for x, y in ((110, 125), (132, 125), (370, 120)):
        pen.rectangle((x, y - 10, x + 13, y), fill=(44, 47, 63))
        pen.polygon([(x - 3, y - 10), (x + 5, y - 16), (x + 16, y - 10)], fill=(77, 65, 77))
        pen.point((x + 7, y - 6), fill=(232, 150, 100))

    x, y = 171 + 49 * sin(tau * phase - .4), 194 + 3 * cos(tau * phase)
    for u, v, length, tone, _ in specks(301, 86):
        rx, ry = x + (u - .53) * 148, y + 3 + v * 22
        pen.line((rx, ry, rx + length * 13, ry),
                 fill=mix((38, 71, 88), (143, 118, 110), tone * (1 - v)))
    hull = [(x - 54, y - 5), (x - 42, y + 3), (x + 40, y + 2), (x + 61, y - 10),
            (x + 38, y + 6), (x - 38, y + 10), (x - 50, y + 4)]
    pen.polygon(hull, fill=(38, 35, 54), outline=(225, 148, 105), width=3)
    pen.pieslice(oval(x - 9, y + 2, 28, 26), 180, 360, fill=(120, 79, 91),
                 outline=(230, 151, 110), width=2)
    for offset in range(-19, 20, 6):
        high = max(0, 1 - (offset / 28) ** 2) ** .5
        pen.line((x - 9 + offset, y + 1, x - 9 + offset / 1.1, y + 1 - high * 23),
                 fill=(195, 135, 101))
    pen.ellipse(oval(x + 35, y - 19, 4, 5), fill=(162, 107, 89))
    pen.line((x + 35, y - 15, x + 32, y + 1), fill=(180, 123, 105), width=4)
    swing = 8 * sin(tau * phase * 3)
    pen.line((x + 31, y - 8, x + 56 + swing, y + 13), fill=(198, 145, 114), width=2)
    return image
