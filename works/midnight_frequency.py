"""A green radio dial inches through a field of static."""

from math import cos, pi, sin, tau

from .drawing import arc_points, backdrop, mix, oval, polar, specks, stars, texture


def draw(phase):
    image, pen = backdrop((6, 18, 22), (17, 34, 34))
    stars(pen, phase, seed=44, count=189, height=240, colors=((22, 46, 51), (106, 154, 138)))
    strength = (.5 + .5 * sin(tau * phase - pi / 2)) ** 4
    for level in range(3):
        trace = []
        for x in range(52, 398, 2):
            ripple = sin(x * .15 - tau * phase * 3 + level) * cos(x * .05 + tau * phase)
            trace.append((x, 47 + level * 10 + ripple * (1 + strength * 9)))
        pen.line(trace, fill=mix((27, 64, 70), (107, 195, 160), (.3 + .7 * strength) / (level + 1)))

    for i in range(12, -1, -1):
        pen.rounded_rectangle((94 + i, 67 + i * .6, 353 + i, 207 + i * .6), radius=14,
                              fill=mix((95, 67, 48), (35, 29, 34), i / 13),
                              outline=(144, 107, 70), width=2)
    texture(pen, 999, 340, (101, 71, 346, 203), (164, 111, 66))
    pen.rounded_rectangle((103, 77, 344, 195), radius=9, fill=(18, 29, 31),
                          outline=(212, 158, 85), width=3)
    pen.rounded_rectangle((110, 82, 337, 185), radius=8, fill=(30, 39, 38),
                          outline=(99, 139, 112), width=2)

    for y in range(97, 171, 6):
        w = 34 * max(0, (1 - ((y - 134) / 40) ** 2)) ** .5
        pen.line((155 - w, y, 155 + w, y), fill=(179, 132, 81), width=3)
        pen.line((155 - w, y + 2, 155 + w, y + 2), fill=(9, 20, 23), width=2)

    cx, cy = 263, 137
    for r in range(54, 1, -1):
        pen.ellipse(oval(cx, cy, r, r * .88),
                    fill=mix((14, 36, 41), (53, 125, 96), (1 - r / 56) * (.8 + strength * .2)))
    pen.ellipse(oval(cx, cy, 54, 48), outline=(207, 171, 102), width=2)
    pen.line(arc_points(cx, cy, 45, 40, .78 * pi, 2.22 * pi),
             fill=(143, 213, 157), width=2)
    for i in range(30):
        angle = pi * (.78 + i / 20)
        pen.line((polar(cx, cy, 38 if i % 4 == 0 else 41, angle, .88),
                  polar(cx, cy, 46, angle, .88)), fill=(168, 235, 174), width=2)
    needle = 1.52 * pi + .56 * sin(tau * phase + .4)
    pen.line(((cx, cy), polar(cx, cy, 46, needle, .88)), fill=(248, 203, 119), width=3)
    pen.ellipse(oval(cx, cy, 9, 8), fill=(10, 26, 29), outline=(139, 193, 148), width=2)
    for x in (136, 313):
        pen.ellipse(oval(x, 189, 11, 10), fill=(92, 81, 64), outline=(219, 167, 107), width=2)
        pen.line((x - 2, 189, x + 3, 184), fill=(244, 199, 126), width=2)
    return image


def captions(phase):
    strength = (.5 + .5 * sin(tau * phase - pi / 2)) ** 4
    return [(262, 159, "ON AIR" if strength > .34 else "TUNING", (183, 243, 181))]
