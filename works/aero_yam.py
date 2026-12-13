"""A tuber drifts across a glossy imaginary desktop landscape."""

from math import cos, sin, tau

from .drawing import W, backdrop, landscape, mix, oval, specks


def draw(phase):
    image, pen = backdrop((22, 87, 136), (41, 126, 112))
    for u, v, length, tone, timing in specks(115, 51):
        x, y = u * W + 16 * sin(tau * (phase + timing)), v * 135
        pen.ellipse(oval(x, y, 4 + length * 37, 1 + length * 6),
                    fill=mix((45, 114, 157), (169, 231, 234), tone * .66))
    for i, (height, sway, color) in enumerate(((156, 31, (33, 118, 100)),
                                                (187, 39, (59, 161, 98)),
                                                (229, 30, (88, 178, 91)))):
        hill = [(x, height + sway * sin(x / 67 + i * 1.22)) for x in range(0, W + 8, 8)]
        landscape(pen, hill, color)
        pen.line(hill, fill=mix(color, (184, 255, 164), .46), width=2)
    for u, v, length, tone, _ in specks(238, 680):
        x, y = u * W, 131 + v * 121
        if y >= 164 + 25 * sin(x / 67):
            pen.line((x, y, x + length * 6, y - length * 2),
                     fill=mix((58, 140, 89), (147, 224, 118), tone * .75))

    cx, cy = 227 + 17 * sin(tau * phase), 117 + 13 * cos(tau * phase)
    angle = -.48 + .13 * cos(tau * phase)

    def xy(x, y):
        return cx + x * cos(angle) - y * sin(angle), cy + x * sin(angle) + y * cos(angle)

    silhouette = [(-83, 6), (-72, -10), (-50, -26), (-19, -35), (14, -33), (47, -25),
                  (70, -13), (84, 0), (76, 11), (49, 18), (18, 27), (-16, 29),
                  (-43, 26), (-66, 17)]
    for size in range(40, 0, -1):
        spot = (40 - size) / 40
        pen.polygon([xy(x * size / 40 - 13 * spot, y * size / 40 - 12 * spot)
                     for x, y in silhouette],
                    fill=mix((96, 43, 145), (231, 139, 218), spot ** .70))
    pen.line([xy(x, y) for x, y in silhouette[:9]], fill=(227, 177, 251), width=2)
    for u, v, length, tone, _ in specks(650, 310):
        x, y = (u - .5) * 157, (v - .5) * 53
        if (x / 81) ** 2 + (y / 27) ** 2 < .87:
            pen.line((xy(x, y), xy(x + 2 + length * 4, y - .5)),
                     fill=mix((109, 58, 155), (252, 183, 231), tone))
    shine = -27 + 16 * sin(tau * phase)
    pen.line([xy(shine - 25, -19), xy(shine - 14, -25), xy(shine + 3, -27), xy(shine + 18, -24)],
             fill=(255, 224, 246), width=3)
    for a, b in ((-8, -8), (17, -13), (32, -4)):
        pen.line((xy(76, 1), xy(85 + a / 2, b), xy(93 + a / 3, b - 2)),
                 fill=(149, 232, 153), width=2)

    for u, v, size, tone, drift in specks(42, 42):
        x = u * W + 8 * sin(tau * (phase + drift))
        y = ((v - phase * (.16 + .10 * int(drift * 2))) % 1) * 218
        radius = 3 + size ** 2 * 18
        ring = mix((80, 175, 179), (198, 250, 232), tone)
        pen.arc(oval(x, y, radius, radius), 4, 355, fill=ring, width=2)
        pen.arc(oval(x - 1, y - 1, radius * .70, radius * .77), 192, 283,
                fill=(198, 247, 235), width=2)
    pen.rounded_rectangle((118, 215, 330, 239), radius=9, fill=(37, 113, 109),
                          outline=(155, 238, 208), width=2)
    return image


def captions(phase):
    return [(224, 227, "YAM VISTA / UPDATE " + ("PAUSED" if phase > .80 else "1 OF 1"),
             (209, 255, 221))]
