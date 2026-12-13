"""A possum considers a reply while the progress bar stalls."""

from math import sin, tau

from .drawing import backdrop, mix, oval, pulse, specks, stars


def draw(phase):
    image, pen = backdrop((14, 12, 33), (40, 32, 62))
    stars(pen, phase, seed=608, count=183, height=232, colors=((50, 42, 79), (138, 126, 188)))
    cx, cy = 226 + 6 * sin(tau * phase), 117 + 3 * sin(tau * phase * 2)
    for radius in range(125, 64, -3):
        pen.ellipse(oval(cx, cy, radius * 1.17, radius * .77),
                    outline=mix((35, 29, 59), (80, 63, 119), (126 - radius) / 62))
    for sign in (-1, 1):
        x, y = cx + sign * 64, cy - 55 + sign * 4
        pen.ellipse(oval(x, y, 24, 31), fill=(80, 65, 108), outline=(172, 146, 198), width=3)
        pen.ellipse(oval(x + 2 * sign, y + 4, 17, 23), fill=(108, 67, 117),
                    outline=(202, 136, 178), width=2)
        pen.arc(oval(x, y, 12, 16), 106, 292, fill=(172, 101, 147), width=3)

    pen.polygon([(cx - 78, cy - 4), (cx - 64, cy - 40), (cx - 30, cy - 58), (cx + 25, cy - 56),
                 (cx + 70, cy - 35), (cx + 79, cy + 10), (cx + 58, cy + 45),
                 (cx + 21, cy + 64), (cx - 33, cy + 63), (cx - 67, cy + 35)],
                fill=(126, 115, 156), outline=(161, 146, 193), width=3)
    pen.polygon([(cx - 54, cy + 33), (cx - 36, cy - 35), (cx - 10, cy - 54),
                 (cx + 19, cy - 44), (cx + 46, cy - 18), (cx + 49, cy + 40),
                 (cx + 21, cy + 63), (cx - 22, cy + 62)],
                fill=(197, 181, 210))
    for u, v, length, tone, _ in specks(206, 1760):
        x, y = (u - .5) * 150, (v - .5) * 115
        if (x / 74) ** 2 + (y / 55) ** 2 > 1:
            continue
        white = 1 - abs(x / 83) - .22 * y / 58
        color = mix((95, 81, 130), (227, 211, 226), white * .83 + (tone - .5) * .6)
        pen.line((cx + x, cy + y, cx + x + x * .06, cy + y + 1 + length * 5), fill=color)
    blink = pulse(phase, .70, .83, .055)
    for sign in (-1, 1):
        x = cx + sign * 32
        pen.ellipse(oval(x, cy - 5, 23, 19), fill=(98, 83, 134))
        eye_y = cy - 4
        pen.ellipse(oval(x, eye_y, 14, max(2, 16 * (1 - blink))), fill=(20, 15, 39),
                    outline=(147, 112, 166), width=2)
        if blink < .65:
            pen.ellipse(oval(x + 3, eye_y - 4, 4, 5), fill=(240, 222, 243))
            pen.ellipse(oval(x - 5, eye_y + 5, 1.6, 2), fill=(171, 137, 193))
        for i in range(5):
            pen.line((cx + sign * 16, cy + 37 + i * 1.5, cx + sign * (54 + i * 6),
                      cy + 24 + i * 7), fill=(177, 151, 187))
    pen.ellipse(oval(cx, cy + 24, 19, 20), fill=(204, 174, 205))
    pen.polygon([(cx - 13, cy + 32), (cx, cy + 29), (cx + 14, cy + 33),
                 (cx + 8, cy + 43), (cx, cy + 47), (cx - 9, cy + 42)],
                fill=(179, 97, 147), outline=(93, 54, 108), width=2)
    pen.line((cx - 4, cy + 34, cx + 4, cy + 34), fill=(245, 163, 194), width=2)

    progress = min(.99, .15 + phase * 3)
    pen.rounded_rectangle((136, 198, 313, 213), radius=4, fill=(23, 18, 44),
                          outline=(153, 125, 198), width=2)
    pen.rectangle((140, 202, 140 + 169 * progress, 209), fill=(176, 140, 229))
    for x in range(143, round(140 + 169 * progress), 7):
        pen.line((x, 202, x + 2, 209), fill=(223, 180, 255))
    return image


def captions(phase):
    progress = min(.99, .15 + phase * 3)
    return [(225, 228, f"THINKING... {int(progress * 100):02}%", (216, 184, 239))]
