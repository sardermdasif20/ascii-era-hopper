"""A spotted cat reaches across a wintry pane of glass."""

from math import cos, sin, tau

from .drawing import W, backdrop, landscape, mix, oval, pulse, specks


def draw(phase):
    image, pen = backdrop((13, 30, 55), (32, 63, 96))
    landscape(pen, [(0, 144), (57, 91), (88, 106), (144, 62), (200, 133), (275, 97),
                    (337, 128), (379, 73), (448, 142)], (46, 75, 110))
    landscape(pen, [(0, 175), (50, 162), (87, 169), (129, 153), (181, 173), (229, 148),
                    (265, 172), (316, 151), (372, 168), (448, 153)], (61, 93, 125))
    for u, v, size, tone, _ in specks(298, 230):
        x, y = u * W, 145 + v * 105
        pen.line((x, y, x + 1 + size * 9, y), fill=mix((61, 103, 134), (132, 172, 190), tone))

    cx, cy = 188 + 3 * cos(tau * phase), 113 + 4 * sin(tau * phase)
    pen.ellipse(oval(cx - 8, cy + 74, 106, 52), fill=(129, 156, 176), outline=(169, 196, 209), width=3)
    for sign in (-1, 1):
        x = cx + sign * 47
        pen.ellipse(oval(x, cy - 44, 21, 21), fill=(169, 187, 198), outline=(121, 145, 167), width=3)
        pen.ellipse(oval(x + sign * 2, cy - 44, 12, 12), fill=(128, 119, 152))
    pen.ellipse(oval(cx, cy, 70, 56), fill=(188, 208, 211), outline=(211, 227, 232), width=3)
    for u, v, size, tone, angle in specks(68, 206):
        x, y = (u - .5) * 171, -65 + v * 181
        on_head = (x / 68) ** 2 + (y / 54) ** 2 < .96
        on_body = (x / 95) ** 2 + ((y - 74) / 43) ** 2 < .98
        if on_body or (on_head and (abs(x) > 31 or y < -22)):
            radius = 3 + size * 6
            pen.arc(oval(cx + x, cy + y, radius, radius * .65), angle * 360, angle * 360 + 260,
                    fill=mix((47, 61, 91), (114, 149, 174), tone * .68), width=2)
    blink = pulse(phase, .77, .91, .062)
    for sign in (-1, 1):
        x = cx + sign * 25
        pen.ellipse(oval(x, cy - 5, 14, 2 + 7 * (1 - blink)), fill=(60, 82, 110))
        if blink < .65:
            pen.ellipse(oval(x + 3, cy - 6, 6, 7), fill=(166, 236, 228))
            pen.ellipse(oval(x + 4, cy - 6, 2.4, 5), fill=(16, 35, 57))
        pen.ellipse(oval(cx + sign * 14, cy + 21, 23, 16), fill=(212, 223, 224))
        for i in range(4):
            pen.line((cx + sign * 15, cy + 20 + i * 3, cx + sign * (53 + i * 5), cy + 16 + i * 8),
                     fill=(229, 241, 238))
    pen.polygon([(cx - 10, cy + 16), (cx + 11, cy + 16), (cx + 1, cy + 25)],
                fill=(104, 63, 103))

    stretch = pulse(phase, .12, .91, .30)
    px, py = 281 + 53 * stretch, 183 - 39 * stretch
    pen.line([(cx + 54, cy + 64), (px - 22, py + 18), (px, py)], fill=(144, 175, 191),
             width=round(31 + 16 * stretch))
    radius = 21 + 10 * stretch
    pen.ellipse(oval(px, py, radius, radius * .85), fill=(193, 212, 225),
                outline=(226, 238, 247), width=3)
    pen.ellipse(oval(px + 1, py + 6, 9 + 3 * stretch, 7 + 4 * stretch), fill=(134, 101, 146))
    for i in range(4):
        pen.ellipse(oval(px + (i - 1.5) * 11, py - 7 - (1 - abs(i - 1.5)) * 4, 4, 4.5),
                    fill=(146, 111, 157))
    tap = (phase - .45) / .37
    if 0 < tap < 1:
        for i in (0, 15, 30):
            r = 34 + tap * 67 + i
            pen.arc(oval(px, py, r, r * .88), 251, 45,
                    fill=mix((37, 71, 107), (169, 235, 247), (1 - tap) * (.8 - i / 90)), width=2)

    for u, v, size, tone, drift in specks(631, 145):
        x = u * W + 8 * cos(tau * (phase + drift))
        y = ((v + phase * .31) % 1) * 252
        pen.line((x, y, x + size * 2, y + size * 3),
                 fill=mix((83, 123, 157), (195, 220, 239), tone), width=1 + int(size > .7))
    return image


def captions(phase):
    if .45 < phase < .86:
        return [(331, 215, "STILL ONLINE?", (209, 245, 255))]
    return []
