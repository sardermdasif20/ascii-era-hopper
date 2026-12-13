"""A neon vending machine drops a small fortune in the rain."""

from math import sin, tau

from .drawing import W, backdrop, label, mix, oval, pulse, smooth, specks, texture


def draw(phase):
    image, pen = backdrop((16, 11, 34), (57, 25, 54))
    for i in range(12, -1, -1):
        radius = 65 + i * 7
        pen.ellipse(oval(229, 198, radius, 34 + i * 2),
                    fill=mix((40, 19, 48), (108, 38, 73), (12 - i) / 13))
    for u, v, length, tone, _ in specks(114, 480):
        x, y = u * W, 198 + v * 53
        pen.line((x, y, x + length * (5 + v * 26), y),
                 fill=mix((53, 29, 67), (164, 75, 114), tone * (1 - abs(x - 235) / 240)))
    for u, v, length, tone, speed in specks(802, 200):
        x, y = u * W, ((v + phase * (1 + int(speed * 2))) % 1) * 250
        pen.line((x, y, x - length * 3, y + length * 11),
                 fill=mix((65, 43, 82), (132, 91, 151), tone * .65))

    for depth in range(28, -1, -1):
        pen.rounded_rectangle((145 + depth, 24 - depth * .21, 296 + depth, 227 - depth * .21),
                              radius=8, fill=mix((72, 38, 91), (31, 23, 55), depth / 28),
                              outline=(113, 69, 118), width=1)
    pen.rounded_rectangle((145, 24, 296, 227), radius=8, fill=(54, 35, 83),
                          outline=(234, 128, 183), width=3)
    pen.rectangle((153, 32, 288, 61), fill=(111, 38, 102), outline=(243, 145, 199), width=2)
    label(pen, (221, 47), "ORACLE", (255, 202, 221), 22)
    pen.rectangle((155, 69, 261, 165), fill=(22, 38, 67), outline=(113, 181, 181), width=3)
    for row in range(3):
        y = 95 + row * 28
        for col in range(4):
            x = 169 + col * 23
            color = [(232, 127, 163), (108, 195, 188), (206, 154, 227)][(col + row) % 3]
            pen.rounded_rectangle((x - 6, y - 16, x + 6, y - 2), radius=2,
                                  fill=mix(color, (33, 39, 68), .40), outline=color)
            pen.line((x - 3, y - 10, x + 3, y - 10), fill=color, width=2)
        pen.line((158, y, 258, y), fill=(122, 200, 201), width=2)
    pen.rectangle((270, 75, 284, 92), fill=(30, 21, 52), outline=(166, 100, 168))
    pen.line((274, 84, 279, 84), fill=(255, 158, 194), width=2)
    for y in range(105, 143, 9):
        pen.ellipse(oval(277, y, 3, 3), fill=(232, 130, 179))
    pen.rounded_rectangle((165, 179, 281, 212), radius=5, fill=(19, 16, 40),
                          outline=(180, 90, 150), width=2)
    pen.line((177, 186, 269, 186), fill=(253, 139, 192), width=2)

    slip = pulse(phase, .24, .96, .14)
    if slip > .03:
        y = 184 + 20 * smooth((phase - .29) / .15)
        dx = 5 * sin(tau * phase * 2)
        shade = mix((56, 32, 79), (254, 185, 206), slip)
        pen.polygon([(200, 183), (243, 183), (246 + dx, y + 10), (201 + dx, y + 8)],
                    fill=shade, outline=(249, 146, 195))
        label(pen, (224 + dx, y + 1), "SOON", (115, 49, 103), 11)

    texture(pen, 907, 64, (150, 215, 312, 249), (170, 83, 126))
    return image
