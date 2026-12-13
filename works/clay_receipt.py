"""An imagined clay receipt, with a complaint etched into the surface."""

from math import cos, sin, tau

from .drawing import backdrop, mix, oval, pulse, scale, specks, stars


def draw(phase):
    image, pen = backdrop((17, 12, 17), (56, 27, 24))
    stars(pen, phase, seed=5, count=78, height=245, colors=((68, 34, 30), (153, 77, 52)))

    left, right = 140 + 6 * cos(tau * phase), 312 + 6 * cos(tau * phase)
    silhouette = [(left + 14, 24), (right - 13, 20), (right, 37), (right + 8, 203),
                  (right - 10, 225), (left + 13, 230), (left - 8, 211), (left - 5, 48)]
    for depth in range(11, -1, -1):
        pen.polygon([(x + depth, y + depth * .55) for x, y in silhouette],
                    fill=scale((166, 80, 52), 1 - depth * .055), outline=(201, 112, 67))
    for u, v, length, tone, _ in specks(40, 3700):
        x, y = left + 2 + u * (right - left - 5), 27 + v * 194
        if (x - left < 14 or right - x < 13) and (y < 43 or y > 209):
            continue
        shine = .65 + .35 * cos((u - .5 + .55 * sin(tau * phase)) * 3.6)
        color = mix((114, 52, 45), (230, 148, 87), tone * shine)
        pen.line((x, y, x + length * 4, y - .5), fill=color, width=2)

    for row in range(7):
        y = 55 + 22 * row
        pen.line((left + 11, y + 14, right - 13, y + 11), fill=(208, 122, 76))
        for col, (a, b, weight, _, _) in enumerate(specks(60 + row, 12)):
            x = left + 15 + col * 12 + 2 * a
            dy = (b - .5) * 9
            if row > 4 and pulse(phase, .15 + (row - 5) * .12, 1.12, .23) < col / 14:
                continue
            wedge = [(x, y + dy), (x + 3, y + dy - 4), (x + 3 + 7 * weight, y + dy + 6)]
            pen.polygon([(x1 + 1, y1 + 2) for x1, y1 in wedge], fill=(231, 141, 91))
            pen.polygon(wedge, fill=(86, 39, 39), outline=(131, 57, 48))
            pen.line((x + 3, y + dy, x + 7, y + dy - 3), fill=(111, 47, 43), width=2)

    pen.ellipse(oval(348, 196, 24, 24), outline=(127, 67, 54), width=2)
    return image


def captions(phase):
    return [(348, 195, "2/5", (243, 163, 106))]
