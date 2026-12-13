"""Earth emerges over a hand-built lunar horizon."""

from math import cos, sin, tau

from .drawing import H, W, backdrop, landscape, mix, oval, specks, stars


def draw(phase):
    image, pen = backdrop((6, 13, 30), (26, 36, 66))
    stars(pen, phase, seed=428, count=250, height=185, colors=((51, 74, 115), (197, 220, 255)))
    cx, cy, radius = 235 + 9 * sin(tau * phase), 102 + 18 * cos(tau * phase), 59

    for j in range(-radius, radius + 1):
        for i in range(-radius, radius + 1, 2):
            if i * i + j * j > radius * radius:
                continue
            u, v = i / radius, j / radius
            z = max(0, 1 - u * u - v * v) ** .5
            coast = sin(u * 7 + v * 4 + .3 + .5 * sin(tau * phase)) + .7 * sin(v * 12 - u * 4)
            coastline = coast + .3 * cos(u * 17 + v * 16)
            cloud = sin(v * 24 + 3 * sin(u * 5 + v * 2)) + .6 * sin((u - v) * 17)
            color = (54, 148, 157) if coastline > .5 else (43, 109, 211)
            if cloud > .75 or v < -.79:
                color = mix(color, (216, 240, 250), min(.9, .30 + cloud * .43))
            light = max(.09, min(1, .53 + z * .45 - .45 * u - .35 * v))
            pen.line((cx + i, cy + j, cx + i + 1, cy + j),
                     fill=mix((17, 28, 63), color, light))
    pen.arc(oval(cx, cy, radius + 1, radius + 1), 129, 301, fill=(162, 217, 255), width=2)
    pen.arc(oval(cx, cy, radius + 4, radius + 4), 170, 265, fill=(71, 125, 198), width=2)

    horizon = [(0, 199), (17, 191), (33, 194), (68, 183), (93, 179), (112, 183),
               (149, 175), (187, 176), (222, 172), (252, 177), (274, 174), (319, 179),
               (346, 184), (384, 185), (422, 193), (448, 191)]
    landscape(pen, horizon, (85, 100, 133))
    for u, v, size, tone, _ in sorted(specks(131, 215), key=lambda point: point[1]):
        x = u * W
        top = 178 + abs(x - 218) * .082
        y = top + v * (H - top)
        rx = 2 + size * (4 + 21 * v)
        ry = 1 + size * (1 + 6 * v)
        pen.ellipse(oval(x, y, rx, ry), fill=mix((36, 47, 76), (89, 109, 146), tone))
        pen.arc(oval(x, y, rx, ry), 12, 174,
                fill=mix((96, 117, 153), (181, 202, 221), tone), width=2)
    pen.line(horizon, fill=(149, 184, 232), width=2)
    return image
