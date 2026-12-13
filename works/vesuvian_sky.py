"""A distant volcanic plume seen above a quiet roofline."""

from math import sin, tau

from .drawing import W, backdrop, landscape, mix, oval, specks, stars, texture


def draw(phase):
    image, pen = backdrop((18, 11, 30), (110, 50, 80))
    stars(pen, phase, seed=326, count=95, height=150, colors=((46, 26, 54), (164, 82, 116)))

    for u, v, size, tone, _ in sorted(specks(913, 205), key=lambda point: point[1], reverse=True):
        age = (v + .14 * sin(tau * phase + u * 3)) % 1
        x = 242 + age * 43 + (u - .5) * (22 + age ** 2 * 242)
        y = 155 - age * 154
        radius = (4 + 19 * size) * (.4 + age * 1.1)
        glow = (1 - age) ** 2 * .64 + .14 * sin(x * .1)
        color = mix(mix((25, 19, 39), (124, 65, 110), tone),
                    (247, 126, 128), max(0, glow) * tone)
        pen.ellipse(oval(x, y, radius * 1.55, radius * .68), fill=color,
                    outline=mix(color, (165, 100, 142), .23))
        pen.arc(oval(x - 1, y - 1, radius * 1.30, radius * .60), 191, 298,
                fill=mix(color, (201, 125, 163), .33), width=2)

    landscape(pen, [(0, 181), (56, 162), (87, 171), (130, 161), (165, 151),
                    (208, 138), (235, 133), (250, 137), (282, 150), (313, 168),
                    (347, 176), (403, 158), (448, 171)], (41, 22, 46))
    pen.line([(129, 165), (208, 138), (235, 133), (250, 137), (281, 150), (300, 162)],
             fill=(190, 90, 112), width=2)
    for u, v, length, tone, _ in specks(185, 280):
        x, y = u * W, 141 + v * 87
        skyline = 135 + abs(x - 235) * .27
        if y > skyline:
            pen.line((x, y, x + 3 + length * 9, y + length * 3),
                     fill=mix((45, 28, 51), (104, 54, 78), tone))
    landscape(pen, [(0, 196), (53, 185), (84, 192), (109, 183), (153, 195),
                    (194, 187), (254, 195), (297, 190), (346, 194), (381, 184),
                    (448, 192)], (23, 16, 31))

    for u, v, width, tone, glow in specks(721, 25):
        x, y = u * W, 192 + v * 46
        width = 8 + width * 19
        height = 7 + tone * 24
        pen.polygon([(x - 3, y), (x + width * .5, y - height - 6), (x + width + 3, y),
                     (x + width, y + height), (x, y + height)], fill=(14, 11, 23),
                    outline=(83, 43, 65))
        if glow > .46:
            pen.rectangle((x + width * .3, y + 4, x + width * .52, y + 7),
                          fill=(224, 112, 133))
    for u, v, size, _, speed in specks(44, 125):
        x, y = (u + .027 * sin(tau * phase + speed * 4)) * W, (v + .14 * phase) % 1 * 220 + 16
        pen.line((x, y, x + size * 4, y + size), fill=mix((111, 56, 89), (226, 131, 160), size))
    texture(pen, 65, 100, (0, 233, W, 252), (92, 48, 71))
    return image
