"""A fictional Pacu Jalur race crew with a dancer on the bow."""

from math import cos, sin, tau

from .drawing import H, W, backdrop, mix, oval, polar, pulse, specks


def draw(phase):
    image, pen = backdrop((14, 33, 53), (28, 83, 91))
    chop = tau * phase
    for u, v, length, tone, speed in specks(229, 1530):
        x = ((u - phase * (1 + int(speed * 2))) % 1) * W
        y = v * H
        streak = (4 + 39 * length ** 2) * (.49 + .65 * v)
        color = mix((28, 66, 94), (115, 176, 171), tone ** 2 * (.48 + .39 * v))
        pen.line((x, y, x + streak, y - streak * .14), fill=color, width=1 + int(v > .8 and tone > .91))

    sway = 11 * sin(chop)
    bob = 3 * cos(2 * chop)

    def xy(x, y):
        return 36 + x + sway, 192 - .225 * x + y + bob

    for u, v, length, intensity, drift in specks(33, 320):
        x = 349 * u
        distance = abs((v - .5) * (25 + u * 50))
        y = (distance + sin(chop * 3 + drift * 10) * 7) * (1 if v > .5 else -1)
        color = mix((56, 121, 145), (188, 234, 213), intensity ** 2 * (1 - distance / 80))
        pen.line((xy(x, y), xy(x - length * 23, y + length * 9)), fill=color, width=2)

    body = [(0, 1), (21, -6), (113, -13), (270, -15), (336, -13), (373, -21),
            (361, -3), (330, 7), (109, 13), (29, 11)]
    pen.polygon([xy(x, y) for x, y in body], fill=(136, 74, 84),
                outline=(249, 186, 111), width=3)
    pen.line([xy(23, 5), xy(117, 7), xy(330, 1), xy(367, -13)],
             fill=(238, 140, 113), width=2)
    for x in range(30, 331, 13):
        pen.line([xy(x, -6), xy(x + 8, 1), xy(x + 12, -6)], fill=(227, 151, 110))
    pen.polygon([xy(322, -11), xy(349, -20), xy(364, -22), xy(351, -12)],
                fill=(224, 139, 87), outline=(255, 207, 123), width=2)

    for i in range(12):
        x = 30 + i * 22
        opposite = 1 if i % 2 == 0 else -1
        stroke = sin(chop * 3 + i * .20)
        bend = -8 + stroke * 5
        top = xy(x + bend, -19)
        hand = xy(x + 10 + stroke * 7, -13 + opposite * 5)
        tip = xy(x - 16 + stroke * 13, opposite * (33 + 6 * stroke))
        pen.line((xy(x, -4), top), fill=(137, 154, 177), width=7)
        pen.ellipse(oval(top[0], top[1] - 4, 4, 5), fill=(231, 167, 127))
        pen.line((top, hand), fill=(222, 154, 125), width=2)
        pen.line((hand, tip), fill=(191, 170, 144), width=2)
        pen.ellipse(oval(tip[0], tip[1], 6, 2.5), fill=(233, 183, 133))
        if stroke > .1:
            for j in range(2, 5):
                pen.line((tip[0] - j * 2, tip[1] + j, tip[0] - j * 4, tip[1] + j + 1),
                         fill=(145, 213, 205))

    x, y = xy(313, -10)
    lift = pulse(phase, .10, .91, .21)
    accent = (255, 210, 128)
    for i in range(38):
        angle = tau * i / 38 + chop
        radius = 62 + 8 * sin(angle * 3 + chop * 2)
        px, py = polar(x, y - 48, radius, angle, .89)
        glint = (.5 + .5 * sin(2 * angle + chop)) ** 2 * lift
        color = mix((39, 79, 107), (253, 192, 106), glint)
        pen.line((px - 1, py, px + 2, py), fill=color, width=2)
        if glint > .7:
            pen.line((px, py - 4, px, py + 4), fill=color)

    lean = 6 * sin(chop * 2)
    shoulder = x + lean, y - 51
    head = (x + lean + 1, y - 65 + 2 * cos(chop * 2))
    for side in (-1, 1):
        pen.line(((x + side * 4, y - 27), (x + side * 12, y - 11), (x + side * 16, y)),
                 fill=(48, 47, 73), width=7)
        pen.line((x + side * 15, y - 1, x + side * 21, y), fill=(231, 177, 119), width=3)
    pen.polygon([(shoulder[0] - 11, shoulder[1]), (shoulder[0] + 11, shoulder[1]),
                 (x + 9, y - 23), (x - 10, y - 25)], fill=(197, 118, 86), outline=accent, width=2)
    pen.line((x, y - 26, shoulder[0] + 4, shoulder[1] + 3), fill=accent, width=2)
    pen.ellipse(oval(*head, 7, 9), fill=(230, 167, 117), outline=(255, 224, 151), width=2)
    pen.arc(oval(head[0], head[1] - 1, 9, 8), 185, 344, fill=(67, 59, 90), width=3)

    for side in (-1, 1):
        roll = sin(chop * 2 + side * 1.12)
        upper = shoulder[0] + side * 8, shoulder[1] + 3
        elbow = shoulder[0] + side * 23, shoulder[1] + 7 - roll * 12
        hand = shoulder[0] + side * (34 + 8 * cos(chop * 2 + side)), shoulder[1] - 8 - roll * 20
        pen.line((upper, elbow, hand), fill=(218, 147, 94), width=6)
        pen.line((elbow, hand), fill=accent, width=2)
        pen.ellipse(oval(*hand, 3, 3), fill=(249, 199, 135))
    return image


def captions(phase):
    return [(111, 32, "AURA FARMING", (255, 209, 139)),
            (110, 48, f"AURA +{100 + int(900 * pulse(phase, .10, .96, .31)):03}", (164, 231, 215))]
