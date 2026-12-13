"""A fictional floppy disk takes the internet back ten years."""

from math import cos, sin, tau

from .drawing import W, backdrop, mix, oval, smooth, specks


def draw(phase):
    image, pen = backdrop((8, 15, 30), (23, 26, 51))
    horizon = 154
    for i in range(-9, 10):
        pen.line((W / 2 + i * 7, horizon, W / 2 + i * 54, 252),
                 fill=(54, 117, 128), width=2)
    for i in range(10):
        offset = ((i / 10 + phase * .3) % 1) ** 2 * 103
        pen.line((0, horizon + offset, W, horizon + offset),
                 fill=mix((33, 75, 96), (74, 163, 153), offset / 106))
    for u, v, size, tone, timing in specks(206, 194):
        x, y = u * W, v * horizon
        sparkle = (.5 + .5 * sin(tau * (phase + timing))) ** 5
        pen.line((x - size * 2, y, x + size * 2, y),
                 fill=mix((41, 46, 89), (147, 200, 201), tone * (.4 + .6 * sparkle)))

    cx = 224 + 17 * sin(tau * phase)
    cy = 115 - 11 * cos(tau * phase)
    turn = .68 + .27 * sin(tau * phase - .4)
    tilt = 12 * cos(tau * phase)

    def xy(x, y, depth=0):
        return cx + x * turn + y * tilt / 75 + depth, cy + y + x * tilt / 90 - depth * .46

    def panel(points, color, outline, depth=0):
        pen.polygon([xy(x, y, depth) for x, y in points], fill=color, outline=outline, width=2)

    body = [(-67, -66), (56, -66), (68, -53), (68, 64), (-67, 64)]
    for depth in range(13, -1, -2):
        panel(body, (48, 55, 96), (99, 152, 166), depth)
    panel(body, (40, 60, 84), (143, 236, 206))
    panel([(-49, -64), (43, -64), (43, -15), (-49, -15)], (132, 164, 173), (201, 241, 221))
    panel([(-16, -60), (16, -60), (16, -20), (-16, -20)], (29, 47, 69), (92, 176, 163))
    panel([(-51, 2), (54, 2), (54, 54), (-51, 54)], (72, 128, 122), (153, 222, 169))
    for y in range(24, 51, 7):
        pen.line((xy(-47, y), xy(48, y)), fill=(181, 244, 179), width=2)
    pen.ellipse(oval(*xy(-60, 54), 2, 2), fill=(251, 175, 115))
    pen.ellipse(oval(*xy(58, -48), 2, 2), fill=(153, 232, 212))

    transfer = smooth((phase - .11) / .40)
    pen.rectangle((121, 215, 327, 229), fill=(15, 24, 45), outline=(81, 169, 162), width=1)
    if transfer > 0:
        pen.rectangle((125, 219, 125 + 198 * transfer, 225), fill=(116, 244, 193))
    return image


def captions(phase):
    year = 2026 - int(10 * smooth((phase - .11) / .40))
    state = "REWINDING" if year != 2016 else "SIGNAL LOST / AGAIN"
    return [(224, 25, f"BOOT YEAR: {year}", (172, 255, 211)), (224, 238, state, (158, 234, 213))]
