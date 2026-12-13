"""A patterned balloon clears the rooftops and drifts into open sky."""

from math import cos, pi, sin, tau

from .drawing import H, W, arc_points, backdrop, landscape, mix, oval, specks, stars


def draw(phase):
    image, pen = backdrop((30, 25, 50), (124, 68, 61))
    stars(pen, phase, seed=311, count=120, height=198, colors=((68, 46, 67), (189, 113, 109)))

    for u, v, width, tone, speed in specks(431, 42):
        x = (u + .04 * sin(tau * phase + speed * 7)) * W
        y = 28 + v * 150
        length = 13 + width * 68
        pen.line([(x, y), (x + length * .35, y - 2), (x + length, y - 1)],
                 fill=mix((67, 45, 70), (145, 88, 98), tone), width=2)

    cx, cy = 226 + 21 * sin(tau * phase), 103 - 23 * sin(tau * phase - .8)
    rx, ry = 58, 76
    for yi in range(-73, 70):
        yy = yi / ry
        half = rx * max(0, 1 - yy * yy) ** .70 * (1 - .22 * yy)
        for xi in range(-round(half), round(half) + 1, 2):
            pinned = xi / max(half, 1)
            rib = (pinned + 1) * 5 + .13 * sin(yy * 6)
            light = .34 + .65 * (1 - abs(pinned + .23) ** 1.65)
            cloth = (237, 177, 108) if int(rib) % 2 == 0 else (118, 128, 173)
            if rib % 1 < .10 or abs(yi) > 61:
                cloth = (228, 193, 128)
            pen.line((cx + xi, cy + yi, cx + xi + 1, cy + yi),
                     fill=mix((42, 34, 57), cloth, light))
    for band in (-47, -38, -5, 23, 30, 48):
        span = rx * (1 - (band / ry) ** 2) ** .70 * (1 - .22 * band / ry)
        pen.line(arc_points(cx, cy + band - 2, span, 5, 0, pi, 30),
                 fill=(253, 212, 135), width=2)
    for i in range(-4, 5):
        x = cx + i * 10
        y = cy - 14 + (1 - (i / 5) ** 2) * 7
        pen.polygon([(x - 4, y), (x, y - 6), (x + 4, y), (x, y + 6)],
                    fill=(240, 203, 131), outline=(136, 91, 84))

    basket = cx + 7 * sin(tau * phase + .6)
    for i in (-13, -7, 7, 13):
        pen.line((cx + i, cy + 61, basket + i * .7, cy + 90), fill=(221, 171, 110), width=2)
    pen.polygon([(basket - 14, cy + 88), (basket + 15, cy + 88), (basket + 11, cy + 102),
                 (basket - 11, cy + 102)], fill=(139, 76, 64), outline=(249, 183, 109), width=2)
    for i in range(-10, 12, 4):
        pen.line((basket + i, cy + 90, basket + i, cy + 101), fill=(211, 130, 77))

    landscape(pen, [(0, 213), (44, 197), (91, 210), (128, 198), (169, 214),
                    (205, 203), (259, 218), (294, 209), (338, 199), (379, 213),
                    (420, 200), (448, 210)], (42, 31, 47))
    for u, v, width, tone, gleam in specks(732, 39):
        x, y = u * W, 226 + v * 19
        width, height = 6 + width * 19, 9 + tone * 32
        pen.polygon([(x - 3, y - height + 5), (x + width * .6, y - height - 6),
                     (x + width + 2, y - height + 5), (x + width, H), (x, H)],
                    fill=(23, 19, 34), outline=(106, 69, 75))
        if gleam > .47:
            pen.rectangle((x + width * .4, y - height + 10, x + width * .4 + 3, y - height + 14),
                          fill=(218, 147, 90))
    return image
