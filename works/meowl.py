"""An original cat-owl wakes up in a moonlit canopy."""

from math import cos, sin, tau

from .drawing import W, backdrop, mix, oval, pulse, specks, stars


def wing(pen, x, y, direction, flare):
    for i in reversed(range(11)):
        root_x = x + direction * (20 + i * 2.9)
        root_y = y + i * 4
        reach = (34 + flare * 50) * (1 - i * .052)
        end_x = root_x + direction * reach
        end_y = root_y + 55 - flare * (73 + i * 4)
        feather = [(root_x - direction * 11, root_y - 6),
                   (end_x - direction * 5, end_y - 9), (end_x, end_y + 5),
                   (end_x - direction * 11, end_y + 13), (root_x, root_y + 23)]
        shade = mix((107, 86, 145), (181, 136, 166), i / 13)
        pen.polygon(feather, fill=shade, outline=(209, 157, 178))
        pen.line((root_x, root_y + 6, end_x - direction * 6, end_y + 4),
                 fill=mix(shade, (239, 209, 198), .37))
        for t in (.35, .58, .77):
            px, py = root_x + (end_x - root_x) * t, root_y + (end_y - root_y) * t
            pen.line((px - direction * 4, py, px + direction * 5, py + 4), fill=(87, 72, 131))


def draw(phase):
    image, pen = backdrop((15, 21, 48), (47, 47, 79))
    stars(pen, phase, seed=634, height=198, count=230,
          colors=((58, 64, 106), (164, 181, 214)))
    for r in range(47, 11, -1):
        pen.ellipse(oval(352, 56, r, r), fill=mix((33, 39, 74), (180, 182, 203), ((47 - r) / 36) ** 2))
    pen.ellipse(oval(361, 50, 26, 26), fill=(23, 29, 60))

    for u, v, length, tone, timing in specks(68, 111):
        x, y = u * W + 21 * sin(tau * phase + timing * 6), 115 + v * 123
        pen.line((x, y, x + 3 + length * 57, y - length * 3),
                 fill=mix((33, 43, 76), (108, 104, 151), tone * .58))

    cx = 224 + 5 * sin(tau * phase)
    cy = 105 + 3 * cos(tau * phase * 2)
    perch_y = 222
    perch = [(58, 252), (131, 233), (203, 222), (263, 219), (336, 205), (408, 179), (448, 181)]
    pen.line(perch, fill=(91, 73, 94), width=13)
    pen.line([(x, y - 4) for x, y in perch], fill=(149, 107, 115), width=2)
    pen.line([(327, 206), (356, 173), (382, 160)], fill=(103, 79, 107), width=4)
    pen.line([(356, 173), (358, 151), (376, 135)], fill=(103, 79, 107), width=2)

    flare = pulse(phase, .26, .95, .25) * (.79 + .18 * sin(tau * phase * 2))
    for sign in (-1, 1):
        wing(pen, cx, cy + 40, sign, flare)
    pen.ellipse(oval(cx, cy + 54, 43, 60), fill=(160, 123, 160), outline=(221, 175, 177), width=2)
    for u, v, size, tone, _ in specks(573, 520):
        x, y = (u - .5) * 84, (v - .5) * 116
        if (x / 41) ** 2 + (y / 55) ** 2 < 1:
            color = mix((102, 82, 140), (223, 182, 193), tone)
            pen.line((cx + x - 2, cy + 54 + y, cx + x, cy + 56 + y + size * 2,
                      cx + x + 2, cy + 55 + y), fill=color)
    for x in (cx - 16, cx + 15):
        for i in range(-1, 2):
            pen.line((x + i * 4 - 2, perch_y - 4, x + i * 4, perch_y + 3),
                     fill=(232, 160, 113), width=2)

    for sign in (-1, 1):
        e = cx + sign * 36
        pen.polygon([(e - sign * 13, cy - 14), (e + sign * 7, cy - 64),
                     (e + sign * 20, cy - 20)], fill=(173, 117, 153), outline=(234, 178, 179), width=2)
        pen.polygon([(e - sign * 2, cy - 20), (e + sign * 8, cy - 53),
                     (e + sign * 14, cy - 24)], fill=(114, 81, 132))
    pen.ellipse(oval(cx, cy - 5, 54, 41), fill=(194, 139, 158), outline=(239, 186, 178), width=3)
    for u, v, size, tone, _ in specks(834, 610):
        x, y = (u - .5) * 105, (v - .5) * 80
        if (x / 52) ** 2 + (y / 39) ** 2 < .94:
            color = mix((148, 97, 143), (247, 201, 188), tone * .8)
            pen.line((cx + x, cy - 5 + y, cx + x + .6, cy - 4 + y + size * 4), fill=color)
    for sign in (-1, 1):
        for i in range(3):
            px = cx + sign * (6 + i * 9)
            pen.line((px, cy - 42 + i * 2, px - sign * 3, cy - 28 - i * 2),
                     fill=(130, 89, 143), width=2)
    blink = pulse(phase, .70, .83, .055)
    for sign in (-1, 1):
        x = cx + sign * 21
        pen.ellipse(oval(x, cy - 11, 12, 2 + 8 * (1 - blink)), fill=(66, 45, 93))
        if blink < .65:
            pen.ellipse(oval(x + 1, cy - 12, 7, 7), fill=(180, 236, 214))
            pen.ellipse(oval(x + 2, cy - 12, 3, 6), fill=(45, 33, 75))
            pen.point((x, cy - 15), fill=(255, 231, 202))
        for i in range(3):
            pen.line((cx + sign * 9, cy + 11 + i * 4,
                      cx + sign * (56 + i * 6), cy + 6 + i * 12), fill=(244, 202, 190))
    pen.polygon([(cx - 7, cy + 9), (cx + 7, cy + 9), (cx, cy + 16)], fill=(113, 63, 107))
    return image


def captions(phase):
    if .34 < phase < .86:
        return [(224, 243, "WHO, ME?", (230, 175, 198))]
    return []
