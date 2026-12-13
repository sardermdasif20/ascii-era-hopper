"""A fictional CRT aquarium makes a dial-up connection."""

from math import sin, tau

from .drawing import backdrop, label, mix, oval, pulse, specks


def fish(pen, x, y, size, phase, facing, color):
    tail = (.80 + .20 * sin(tau * phase * 7)) * size
    pen.polygon([(x - facing * size * .5, y), (x - facing * size * 1.65, y - tail * .55),
                 (x - facing * size * 1.43, y + tail * .64)], fill=color,
                outline=mix(color, (173, 255, 231), .5))
    pen.ellipse(oval(x, y, size, size * .5), fill=color,
                outline=mix(color, (196, 255, 234), .62), width=2)
    pen.ellipse(oval(x + facing * size * .54, y - size * .13, 2, 2), fill=(15, 42, 55))
    pen.arc(oval(x - facing * size * .02, y, size * .37, size * .38), 75, 235,
            fill=mix(color, (16, 104, 120), .57), width=2)


def draw(phase):
    image, pen = backdrop((12, 19, 39), (16, 63, 74))
    for n in range(10):
        pen.rounded_rectangle((64 + n * 2, 18 + n * 2, 384 - n * 2, 224 - n * 2),
                              radius=21 - n, fill=mix((43, 62, 89), (91, 150, 152), n / 10),
                              outline=(83, 129, 149), width=1)
    pen.rounded_rectangle((84, 36, 364, 192), radius=11, fill=(9, 44, 65),
                          outline=(155, 227, 211), width=2)
    online = pulse(phase, .15, .95, .17)
    for y in range(61, 190, 3):
        pen.line((88, y, 360, y), fill=mix((15, 48, 70), (41, 118, 130), online * (y - 57) / 140))
    for u, v, size, tone, timing in specks(72, 180):
        x = 89 + u * 268
        y = 61 + ((v + .03 * sin(tau * phase) - phase * 2) % 1) * 124
        color = mix((44, 105, 121), (173, 248, 226), tone * online)
        pen.arc(oval(x, y, size * 3, size * 3), 110, 340, fill=color)
    for index, (u, v, size, _, hue) in enumerate(specks(338, 9)):
        x = 224 + (92 + 18 * u) * sin(tau * phase + u * 8)
        y = 77 + v * 91 + 6 * sin(tau * phase * 2 + index)
        facing = 1 if sin(tau * phase + u * 8 + tau / 4) > 0 else -1
        color = mix((71, 163, 165), (240, 171, 152), hue)
        if online > index / 12:
            fish(pen, x, y, 6 + size * 13, phase + index / 11, facing, color)
    if online < .66:
        pen.rounded_rectangle((145, 100, 303, 145), radius=4, fill=(12, 53, 65), outline=(81, 161, 168))
        label(pen, (224, 120), "DIALING" + "." * (1 + int(phase * 17) % 3), (192, 254, 226), 15)
    for x in range(89, 362, 8):
        pen.line((x, 186, x + 3, 186), fill=(90, 160, 164))
    pen.rectangle((87, 41, 361, 60), fill=(29, 90, 113))
    label(pen, (101, 51), "AQUARIUM.EXE", (194, 255, 226), 12, "lm")
    label(pen, (345, 51), "[x]", (194, 255, 226), 11)
    label(pen, (224, 205), "CONNECTED" if online > .7 else "MODEM ACTIVE",
          (211, 251, 224), 10)
    pen.ellipse(oval(337, 206, 3, 3), fill=(142, 255, 203) if online > .7 else (104, 137, 154))
    pen.polygon([(174, 224), (275, 224), (299, 238), (151, 238)],
                fill=(32, 71, 87), outline=(98, 155, 151), width=2)
    return image
