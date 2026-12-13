"""A young macaque hugs a moon-shaped plush in an imagined clearing."""

from math import cos, sin, tau

from .drawing import W, backdrop, mix, oval, pulse, specks, texture


def draw(phase):
    image, pen = backdrop((18, 19, 26), (62, 40, 34))
    for x, weight, tint, tilt, leaves in specks(72, 19):
        root, width = x * W, 4 + weight * 18
        canopy = root + (tilt - .5) * 55
        color = mix((27, 24, 30), (67, 65, 53), tint)
        pen.polygon([(root - width, 225), (canopy, 0), (canopy + width, 0), (root + width, 225)],
                    fill=color)
        pen.line((canopy + width, 13, root + width, 219), fill=mix(color, (103, 99, 64), leaves))
    for u, v, size, tone, height in specks(804, 286):
        x, y = W * u, v * 251
        if y < 44 or y > 189 or abs(x - 220) > 102:
            pen.ellipse(oval(x, y, 2 + size * 6, 1 + size * 2),
                        fill=mix((40, 52, 48), (133, 129, 83), .67 * tone))
    pen.ellipse(oval(228, 223, 141, 23), fill=(45, 28, 29))
    texture(pen, 31, 170, (25, 211, 423, 248), (123, 86, 58))

    cx = 205 + 4 * sin(tau * phase)
    lift = 4 * cos(tau * phase)
    fur = (157, 107, 81)
    pen.ellipse(oval(cx - 1, 171 + lift, 72, 58), fill=(112, 67, 57),
                outline=(162, 107, 74), width=2)
    for sign in (-1, 1):
        ex = cx + sign * 47
        pen.ellipse(oval(ex, 91 + lift, 19, 23), fill=(120, 71, 66), outline=(204, 139, 102), width=2)
        pen.ellipse(oval(ex, 92 + lift, 11, 14), fill=(181, 109, 92))
    pen.ellipse(oval(cx, 107 + lift, 55, 57), fill=fur, outline=(209, 147, 102), width=3)
    texture(pen, 145, 1900, (cx - 66, 54 + lift, cx + 64, 224 + lift), (230, 151, 101),
            lambda x, y: ((x - cx) / 54) ** 2 + ((y - 106 - lift) / 56) ** 2 < 1
            or ((x - cx) / 70) ** 2 + ((y - 168 - lift) / 54) ** 2 < 1)
    for sign in (-1, 1):
        pen.ellipse(oval(cx + sign * 17, 107 + lift, 23, 25), fill=(223, 150, 114))
    pen.ellipse(oval(cx + 2, 130 + lift, 25, 21), fill=(230, 158, 120))
    pen.arc(oval(cx + 2, 133 + lift, 22, 16), 13, 167, fill=(140, 80, 66), width=2)
    blink = pulse(phase, .75, .88, .056)
    for sign in (-1, 1):
        x = cx + sign * 19
        pen.ellipse(oval(x, 109 + lift, 7, 1 + (1 - blink) * 9), fill=(53, 26, 30))
        if blink < .65:
            pen.ellipse(oval(x + 2, 106 + lift, 2, 2), fill=(255, 218, 172))
    pen.ellipse(oval(cx + 2, 128 + lift, 8, 4), fill=(128, 68, 61))

    squeeze = pulse(phase, .27, .88, .22)
    px, py = 268 - squeeze * 15, 171 + lift - 6 * squeeze
    for radius in range(47, 1, -1):
        pen.ellipse(oval(px, py, radius, radius * (1 - .13 * squeeze)),
                    fill=mix((153, 82, 89), (250, 188, 132), 1 - radius / 48))
    pen.arc(oval(px, py, 43, 41 - 6 * squeeze), 178, 307, fill=(249, 203, 151), width=3)
    for x, y in ((-15, -3), (9, -8)):
        pen.arc(oval(px + x, py + y, 7, 4), 10, 170, fill=(113, 63, 83), width=2)
    pen.arc(oval(px - 1, py + 4, 12, 8), 15, 155, fill=(136, 68, 83), width=2)
    pen.line([(cx - 46, 154 + lift), (cx - 28, 192 + lift), (px - 14, py + 26)],
             fill=(183, 115, 82), width=19)
    pen.ellipse(oval(px - 13, py + 25, 13, 8), fill=(222, 151, 112))
    pen.ellipse(oval(px + 35, py + 13, 12, 9), fill=(211, 138, 104))
    for u, v, size, tone, drift in specks(819, 44):
        x, y = u * W + 13 * sin(tau * (phase + drift)), v * 229
        if abs(x - cx) > 80 or y < 55:
            color = mix((126, 117, 67), (253, 229, 129), tone * (.5 + .5 * cos(tau * (phase + drift))))
            pen.ellipse(oval(x, y, 1 + size * 2, 1 + size), fill=color)
    return image
