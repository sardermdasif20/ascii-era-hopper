"""Small drawing primitives shared by the artwork modules."""

from functools import lru_cache
from math import cos, pi, sin, tau
import random

from PIL import Image, ImageDraw, ImageFont

W, H = 448, 252


def clamp(value, lower=0, upper=1):
    return min(upper, max(lower, value))


def smooth(value):
    value = clamp(value)
    return value * value * (3 - 2 * value)


def pulse(phase, start, end, fade=.12):
    return smooth((phase - start) / fade) * smooth((end - phase) / fade)


def mix(first, second, weight):
    weight = clamp(weight)
    return tuple(round(a + (b - a) * weight) for a, b in zip(first, second))


def scale(color, value):
    return tuple(round(clamp(channel * value, 0, 255)) for channel in color)


def oval(x, y, rx, ry):
    return x - rx, y - ry, x + rx, y + ry


def polar(x, y, radius, angle, squash=1):
    return x + cos(angle) * radius, y + sin(angle) * radius * squash


def backdrop(top, bottom):
    image = Image.new("RGB", (W, H))
    pen = ImageDraw.Draw(image)
    for y in range(H):
        pen.line((0, y, W, y), fill=mix(top, bottom, y / (H - 1)))
    return image, pen


@lru_cache(maxsize=None)
def specks(seed, count):
    rng = random.Random(seed)
    return tuple(tuple(rng.random() for _ in range(5)) for _ in range(count))


def stars(pen, phase, seed=7, count=100, height=152, colors=((28, 30, 45), (111, 130, 157))):
    for u, v, lifetime, intensity, size in specks(seed, count):
        x, y = u * W, v * height
        glint = .65 + .35 * sin(tau * (phase + lifetime)) ** 4
        color = mix(*colors, intensity * glint)
        pen.line((x - size, y, x + size + .3, y), fill=color, width=1)
        if intensity > .88:
            pen.line((x, y - 2, x, y + 2), fill=color, width=1)


def landscape(pen, points, color):
    pen.polygon([*points, (W, H), (0, H)], fill=color)


def arc_points(x, y, rx, ry, start=0, end=tau, steps=48):
    return [
        (x + rx * cos(start + (end - start) * i / steps),
         y + ry * sin(start + (end - start) * i / steps))
        for i in range(steps + 1)
    ]


@lru_cache(maxsize=None)
def tiny_font(size):
    return ImageFont.load_default(size=size)


def label(pen, position, content, fill, size=13, anchor="mm"):
    pen.text(position, content, font=tiny_font(size), fill=fill, anchor=anchor,
             stroke_width=0)


def texture(pen, seed, count, box, color, predicate=None):
    left, top, right, bottom = box
    for u, v, length, tone, slope in specks(seed, count):
        x = left + u * (right - left)
        y = top + v * (bottom - top)
        if predicate is None or predicate(x, y):
            pen.line((x, y, x + length * 5 + 1, y + (slope - .5) * 2),
                     fill=scale(color, .5 + tone * .6), width=1)
