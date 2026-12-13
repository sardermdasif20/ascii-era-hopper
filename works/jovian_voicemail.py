"""An unmanned probe sends a mundane transmission from Jupiter."""

from math import cos, hypot, sin, tau

from .drawing import W, backdrop, mix, oval, pulse, specks, stars

BANDS = [(103, 73, 101), (182, 117, 121), (239, 191, 148), (198, 131, 109),
         (244, 208, 170), (132, 91, 109), (231, 163, 126), (244, 207, 165)]


def draw(phase):
    image, pen = backdrop((11, 12, 26), (31, 26, 48))
    stars(pen, phase, seed=564, count=240, height=222, colors=((60, 61, 93), (167, 193, 214)))
    cx, cy, radius = 157 + 10 * cos(tau * phase), 113, 77
    for j in range(-radius, radius + 1):
        for i in range(-radius, radius + 1, 2):
            distance = (i / radius) ** 2 + (j / radius) ** 2
            if distance > 1:
                continue
            u, v = i / radius, j / radius
            depth = max(0, 1 - distance) ** .5
            rotation = .6 * sin(tau * phase)
            stripes = (v + .14 * u + .027 * sin(13 * u + v * 11 - rotation)
                       + .045 * sin(v * 8 + u * 5 + rotation))
            lookup = (stripes + 1) * 5.3
            slot = int(lookup)
            color = mix(BANDS[slot % len(BANDS)], BANDS[(slot + 1) % len(BANDS)], lookup - slot)
            spot = hypot((u - .31 - .09 * cos(tau * phase)) * .69, (v - .31 + .12 * u) * 2.9)
            if spot < .19:
                color = mix(color, (198, 69, 82), .78 - spot * 2 + .12 * sin(spot * 126))
            light = .30 + .55 * depth - .28 * u - .2 * v
            pen.line((cx + i, cy + j, cx + i + 1, cy + j), fill=mix((42, 31, 54), color, light))
    pen.arc(oval(cx, cy, radius + 1, radius + 1), 141, 278, fill=(245, 199, 157), width=2)
    pen.arc(oval(cx, cy, radius + 5, radius + 5), 164, 260, fill=(120, 94, 123), width=2)

    tx = 300 + 37 * sin(tau * phase)
    ty = 107 - 25 * cos(tau * phase)
    for index in range(32):
        x = tx - 30 - index * 3.1
        y = ty + 10 + index * .78 + sin(index * .66 - tau * phase * 3) * index / 9
        pen.line((x, y, x - 3, y + .5),
                 fill=mix((136, 88, 113), (126, 232, 229), (1 - index / 32) ** 2), width=2)
    pen.polygon([(tx - 23, ty - 3), (tx + 7, ty - 10), (tx + 25, ty + 1), (tx + 14, ty + 11),
                 (tx - 16, ty + 10)], fill=(114, 181, 201), outline=(206, 244, 239), width=2)
    for sign in (-1, 1):
        pen.polygon([(tx - 3, ty + 3), (tx - 8, ty + sign * 23),
                     (tx + 14, ty + sign * 34), (tx + 6, ty + sign * 9)],
                    fill=(82, 113, 168), outline=(153, 217, 229), width=2)
    pen.arc(oval(tx + 21, ty - 5, 12, 8), 281, 100, fill=(240, 240, 200), width=2)
    pen.ellipse(oval(tx + 24, ty, 2, 2), fill=(251, 204, 139))

    strength = .38 + .62 * pulse(phase, .23, .79, .19)
    pen.line((25, 213, W - 25, 213), fill=(52, 73, 102))
    trace = []
    for x, _, rate, tone, _ in specks(103, 190):
        position = 27 + x * (W - 55)
        magnitude = strength * (1 + tone * 14) * abs(sin(x * 13 + phase * tau)) ** 2
        y = 213 + magnitude * sin(x * 267 - phase * tau * 3 + rate)
        trace.append((position, y))
    pen.line(sorted(trace), fill=(108, 215, 213), width=2)
    return image


def captions(phase):
    state = "PARKING VALIDATED?" if .39 < phase < .78 else "SEARCHING FOR SIGNAL"
    return [(322, 30, "REC / JOVIAN PROBE", (239, 188, 152)),
            (224, 233, state, (151, 247, 227))]
