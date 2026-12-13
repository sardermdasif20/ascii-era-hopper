"""A snail takes the stand in an illuminated manuscript margin."""

from math import cos, sin, tau

from .drawing import backdrop, mix, oval, polar, pulse, specks, texture


def draw(phase):
    image, pen = backdrop((14, 24, 21), (33, 37, 22))
    gold = (182, 149, 79)
    for inset in (17, 22):
        pen.rectangle((inset, inset, 448 - inset, 252 - inset), outline=gold, width=1)

    for x in range(32, 424, 16):
        for y in (28, 223):
            pen.polygon([(x - 3, y), (x, y - 4), (x + 3, y), (x, y + 4)],
                        fill=(114, 116, 65))
    for u, v, size, _, _ in specks(635, 160):
        x, y = 35 + u * 378, 38 + v * 176
        pen.line((x - size * 2, y, x + size * 2, y), fill=(91, 87, 50))
    for side in (-1, 1):
        for step in range(12):
            y = 47 + step * 14
            x = 225 + side * (179 + 8 * sin(step * .8))
            pen.ellipse(oval(x, y, 4, 6), outline=gold)
            pen.line((x, y, x + side * 12, y - 5), fill=(106, 130, 73))
    pen.line((66, 197, 382, 197), fill=gold, width=2)
    texture(pen, 67, 151, (64, 197, 383, 222), (142, 161, 68))

    motion = 16 * sin(tau * phase - .4)
    center = 197 + motion
    body = [(center - 80, 190), (center - 53, 176), (center + 18, 175),
            (center + 61, 165), (center + 71, 145), (center + 89, 143),
            (center + 103, 154), (center + 96, 182), (center + 73, 193),
            (center + 27, 194)]
    pen.polygon(body, fill=(104, 151, 77), outline=(208, 212, 114), width=3)
    texture(pen, 734, 160, (center - 55, 154, center + 94, 190), (191, 210, 115),
            lambda x, y: y > 178 or (x > center + 68 and y > 156))
    sx, sy = center - 9, 128
    for radius in range(56, 1, -1):
        color = mix((137, 64, 57), (211, 171, 90), 1 - radius / 59)
        pen.ellipse(oval(sx, sy, radius, radius * .92), fill=color)
    for u, v, tone, length, _ in specks(585, 640):
        r, a = 55 * u ** .5, tau * v
        x, y = polar(sx, sy, r, a, .92)
        pen.line((x, y, x + 1 + length * 4, y - length),
                 fill=mix((134, 66, 53), (244, 191, 92), .76 * tone), width=2)
    stroke = []
    for i in range(220):
        radius, angle = 3 + i * .24, i * .082 + .25 * sin(tau * phase)
        stroke.append(polar(sx, sy, radius, angle, .92))
    pen.line(stroke, fill=(95, 55, 45), width=7)
    pen.line([(x - 1, y - 2) for x, y in stroke], fill=(253, 207, 114), width=2)
    pen.ellipse(oval(sx, sy, 57, 52), outline=(221, 175, 89), width=2)

    for x, y, sign in ((center + 78, 149, -1), (center + 94, 151, 1)):
        tip = (x + 10 * sign + 5 * sin(tau * phase), y - 32 + 3 * cos(tau * phase))
        pen.line([(x, y), (x, y - 16), tip], fill=(185, 206, 101), width=4)
        pen.ellipse(oval(*tip, 6, 6), fill=(200, 213, 122), outline=(112, 150, 79), width=2)
        pen.ellipse(oval(tip[0] + 1, tip[1], 2.4, 3.1), fill=(32, 49, 27))
    return image


def captions(phase):
    text = "CASE 17 / EXCESSIVE HASTE"
    if pulse(phase, .30, .93) > .3:
        text = "VERDICT / STILL PENDING"
    return [(224, 52, text, (225, 203, 121))]
