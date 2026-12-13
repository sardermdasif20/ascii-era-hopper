"""Unusual merchandise rotates over a fictional returns counter."""

from math import cos, sin, tau

from .drawing import W, backdrop, mix, oval, pulse, specks

CUBE = [(-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1),
        (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)]
FACES = [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4),
         (3, 2, 6, 7), (0, 3, 7, 4), (1, 2, 6, 5)]


def cube(pen, x, y, size, angle, palette):
    points = []
    for a, b, c in CUBE:
        side = a * cos(angle) - c * sin(angle)
        depth = a * sin(angle) + c * cos(angle)
        vertical = b * .91 + depth * .40
        depth = depth * .91 - b * .40
        perspective = size / (1 + depth * .15)
        points.append((x + side * perspective, y + vertical * perspective, depth))
    ordered = sorted(enumerate(FACES), key=lambda pair: sum(points[i][2] for i in pair[1]), reverse=True)
    for i, face in ordered:
        outline = [points[index][:2] for index in face]
        center_x = sum(px for px, _ in outline) / 4
        center_y = sum(py for _, py in outline) / 4
        shade = palette[i % len(palette)]
        pen.polygon(outline, fill=shade, outline=mix(shade, (255, 221, 248), .50), width=2)
        for radius in range(4, 1, -1):
            pen.line([(center_x + (px - center_x) * radius / 5,
                       center_y + (py - center_y) * radius / 5)
                      for px, py in (*outline, outline[0])],
                     fill=mix(shade, (42, 28, 76), .14 + radius * .03))


def draw(phase):
    image, pen = backdrop((26, 18, 52), (50, 30, 71))
    pen.polygon([(0, 0), (114, 55), (114, 164), (0, 247)], fill=(56, 34, 86))
    pen.polygon([(W, 0), (334, 55), (334, 164), (W, 247)], fill=(35, 44, 80))
    pen.polygon([(0, 246), (114, 164), (334, 164), (W, 246), (W, 252), (0, 252)], fill=(57, 48, 85))
    pen.rectangle((114, 54, 334, 164), fill=(40, 30, 72), outline=(96, 93, 154), width=2)
    for x in range(-100, 550, 37):
        pen.line((224 + (x - 224) * .28, 164, x, 252), fill=(112, 88, 147))
    for y in (169, 177, 188, 205, 229, 251):
        pen.line((0, y, W, y), fill=(102, 79, 137))
    for u, v, size, tone, _ in specks(141, 140):
        x, y = u * W, v * 165
        pen.line((x, y, x + size * 4, y), fill=mix((63, 50, 99), (145, 97, 162), tone))

    counter = [(101, 194), (125, 176), (322, 176), (347, 194), (339, 218), (108, 218)]
    pen.polygon(counter, fill=(71, 56, 112), outline=(197, 149, 225), width=3)
    pen.line((103, 194, 345, 194), fill=(218, 139, 226), width=2)
    pen.ellipse(oval(224, 180, 51, 11), fill=(38, 30, 71), outline=(178, 111, 202), width=2)

    lone = 65 + 4 * sin(tau * phase)
    for radius in range(28, 1, -1):
        pen.ellipse(oval(lone, 139, radius, radius),
                    fill=mix((82, 98, 167), (136, 249, 206), 1 - radius / 29))
    pen.arc(oval(lone, 139, 27, 27), 181, 284, fill=(176, 247, 215), width=2)
    pen.polygon([(355, 168), (385, 110), (421, 168)], fill=(206, 125, 123),
                outline=(255, 210, 146), width=2)
    pen.polygon([(385, 110), (421, 168), (411, 179), (385, 142)], fill=(124, 77, 134))

    palette = [(224, 125, 211), (105, 166, 227), (235, 169, 131), (122, 80, 178)]
    cube(pen, 224, 121 - 14 * sin(tau * phase), 34, tau * phase, palette)
    if pulse(phase, .28, .81) > .3:
        for x in (161, 287):
            pen.line((x - 5, 141, x + 5, 141), fill=(157, 236, 219), width=2)
            pen.line((x, 136, x, 146), fill=(157, 236, 219), width=2)
    return image


def captions(phase):
    status = "RECEIPT: 3 SIDES MISSING" if .38 < phase < .79 else "PLEASE PLACE SHAPE HERE"
    return [(224, 31, "RETURNS / GEOMETRY", (238, 204, 246)),
            (224, 207, status, (234, 178, 237))]
