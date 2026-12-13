"""A corona reveals itself over an imagined Anatolian landscape."""

from math import cos, sin, tau

from .drawing import W, backdrop, landscape, mix, oval, polar, pulse, specks, stars, texture


def draw(phase):
    totality = pulse(phase, .02, .94, .33)
    image, pen = backdrop((8, 7, 17), mix((62, 24, 35), (42, 18, 33), totality))
    stars(pen, phase, count=143, height=179, colors=((49, 30, 49), (160, 94, 103)))

    cx, cy = 226, 104
    for radius in range(93, 49, -1):
        heat = (1 - (radius - 49) / 45) ** 2
        pen.ellipse(oval(cx, cy, radius * 1.16, radius * .87),
                    fill=mix((14, 8, 19), (135, 47, 42), heat * (.58 + totality * .42)))

    for a, reach, hue, kink, thick in specks(811, 520):
        angle = tau * a
        beam = (.38 + .62 * abs(cos(angle * 3 + .3)) ** 2)
        length = 6 + reach ** 2 * 57 * beam
        flutter = 1 + .11 * sin(tau * phase + angle * 9)
        color = mix((173, 52, 48), (255, 174, 87), hue ** 2)
        pen.line([polar(cx, cy, 47, angle),
                  polar(cx, cy, 47 + length * .53, angle + (kink - .5) * .17),
                  polar(cx, cy, 47 + length * flutter, angle + (kink - .5) * .35)],
                 fill=mix((37, 14, 24), color, (.45 + hue * .55) * (.55 + .45 * totality)),
                 width=2 if thick > .84 else 1)

    pen.ellipse(oval(cx, cy, 51, 51), fill=(158, 48, 41))
    pen.ellipse(oval(cx, cy, 48, 48), fill=(255, 170, 82), outline=(255, 215, 136), width=2)
    moon_x = cx + 26 * sin(tau * (phase - .47))
    pen.ellipse(oval(moon_x, cy - 1, 45.7, 46), fill=(8, 6, 14))
    for angle, intensity, *_ in specks(132, 22):
        theta = angle * tau
        r = 51 + intensity * 3
        x, y = polar(cx, cy, r, theta)
        if (x - moon_x) ** 2 + (y - cy + 1) ** 2 > 48 ** 2:
            pen.point((x, y), fill=(255, 224, 172))

    landscape(pen, [(0, 156), (20, 148), (54, 158), (81, 147), (115, 160), (151, 155),
                    (181, 170), (211, 165), (240, 171), (282, 161), (319, 165), (362, 145),
                    (395, 153), (412, 143), (448, 157)], (50, 25, 39))
    landscape(pen, [(0, 172), (32, 167), (67, 175), (100, 169), (127, 185), (164, 176),
                    (201, 188), (237, 177), (271, 188), (300, 177), (335, 170),
                    (366, 175), (400, 165), (448, 159)], (37, 21, 33))
    landscape(pen, [(0, 200), (47, 187), (89, 190), (128, 207), (187, 204), (224, 218),
                    (271, 210), (332, 199), (380, 185), (412, 189), (448, 181)], (20, 14, 24))
    for u, v, length, tone, side in specks(987, 540):
        x, y = u * W, 152 + v * 50
        ridge = 168 - .07 * abs(x - 226)
        if ridge + 5 < y < ridge + 23:
            pen.line((x, y, x + length * 7, y + (side - .48) * 5),
                     fill=mix((72, 34, 49), (137, 65, 64), tone * .63))
    for x, y, width, height in [(38, 193, 13, 63), (65, 191, 11, 51), (89, 196, 8, 31),
                                (373, 191, 12, 39), (407, 188, 16, 65)]:
        pen.polygon([(x - 3, y), (x, y - height), (x + width - 2, y - height - 2),
                     (x + width, y)], fill=(12, 10, 18), outline=(98, 48, 50))
        pen.rectangle((x - 3, y - height - 3, x + width + 1, y - height + 1),
                      fill=(76, 36, 44))
        pen.line((x + width - 3, y - height + 3, x + width - 2, y - 4),
                 fill=(65, 33, 40), width=2)
    texture(pen, 617, 350, (0, 184, W, 250), (104, 49, 55),
            lambda x, y: y > 218 - .14 * abs(x - 226))
    return image
