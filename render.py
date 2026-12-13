"""Render ASCII Era Hopper scenes to images, ASCII text, a terminal, or MP4 video."""

import argparse
from functools import lru_cache
from importlib import import_module
import json
from pathlib import Path
import shutil
import string
import subprocess
import sys
import time

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
CATALOG = {
    piece["id"]: piece
    for piece in json.loads((ROOT / "web" / "catalog.json").read_text(encoding="utf-8"))
}
WIDTH, HEIGHT = 896, 500
CELL_W, CELL_H = 8, 10
COLS, ROWS = WIDTH // CELL_W, HEIGHT // CELL_H
DURATION, FPS = 8, 16
PAPER = (11, 9, 15)
INKS = (".,`", ".:',", ":;~^", "-+^=", "=+<>", "*x%#", "#%&M", "@MW#")
FONT_NAMES = (
    "DejaVuSansMono.ttf",
    "LiberationMono-Regular.ttf",
    "/System/Library/Fonts/Supplemental/Courier New.ttf",
    "C:/Windows/Fonts/consola.ttf",
)


@lru_cache(maxsize=1)
def masks():
    """Cache centered masks for the printable glyphs used by the renderer."""
    font = None
    for name in FONT_NAMES:
        try:
            font = ImageFont.truetype(name, 13)
            break
        except OSError:
            continue
    if font is None:
        font = ImageFont.load_default(size=12)

    atlas = {}
    for symbol in string.printable[:95]:
        tile = Image.new("L", (CELL_W, CELL_H))
        ImageDraw.Draw(tile).text((CELL_W / 2, CELL_H - 2), symbol, font=font,
                                  fill=255, anchor="ms")
        atlas[symbol] = tile
    return atlas


def cells(source, captions=()):
    """Sample the scene into a rectangular grid and assign density and color."""
    text = {}
    for center, middle, message, color in captions:
        start = round(center / 4 - len(message) / 2)
        row = round(middle * ROWS / 252)
        text.update({(start + index, row): (symbol, color) for index, symbol in enumerate(message)})
    sample = source.resize((COLS, ROWS), Image.Resampling.BOX)
    for index, rgb in enumerate(sample.get_flattened_data()):
        y, x = divmod(index, COLS)
        if (x, y) in text:
            yield x, y, *text[x, y]
            continue
        signature = (x * 109 + y * 163 + x * y * 31) % 97
        signal = (max(rgb) * .75 + sum(rgb) / 12) / 255
        if signal < .13 + .045 * (signature / 96):
            continue
        band = min(len(INKS) - 1, int(max(0, signal - .13) * 10 + signature / 175))
        options = INKS[band]
        symbol = options[signature % len(options)]
        light = tuple(min(255, int(value * 1.40 + 10 + signal * 7)) for value in rgb)
        yield x, y, symbol, light


def image_frame(source, captions=()):
    """Print glyphs over a dim, softened version of their color field."""
    glow = source.resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR)
    glow = glow.filter(ImageFilter.GaussianBlur(12)).point(lambda value: int(value * .20))
    frame = ImageChops.add(Image.new("RGB", (WIDTH, HEIGHT), PAPER), glow)
    atlas = masks()
    for x, y, symbol, color in cells(source, captions):
        frame.paste(color, (x * CELL_W, y * CELL_H, (x + 1) * CELL_W, (y + 1) * CELL_H),
                    atlas[symbol])
    return frame


def text_frame(source, captions=(), ansi=False):
    """Format the same character grid, optionally adding terminal truecolor."""
    matrix = [[" "] * COLS for _ in range(ROWS)]
    for x, y, symbol, (red, green, blue) in cells(source, captions):
        matrix[y][x] = f"\x1b[38;2;{red};{green};{blue}m{symbol}" if ansi else symbol
    ending = "\x1b[0m\n" if ansi else "\n"
    return ending.join("".join(row) for row in matrix) + ("\x1b[0m" if ansi else "")


def write_video(destination, draw):
    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg is None:
        raise SystemExit("Install FFmpeg to export MP4 video.")
    command = [ffmpeg, "-y", "-hide_banner", "-loglevel", "error", "-f", "rawvideo",
               "-pix_fmt", "rgb24", "-s", f"{WIDTH}x{HEIGHT}", "-r", str(FPS),
               "-i", "-", "-an", "-c:v", "libx264", "-threads", "2", "-preset", "fast",
               "-crf", "21", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(destination)]
    try:
        with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
            for index in range(DURATION * FPS):
                frame = image_frame(*draw(index / (DURATION * FPS)))
                encoder.stdin.write(frame.tobytes())
            encoder.stdin.close()
            if encoder.wait():
                raise SystemExit(f"FFmpeg could not finish {destination}")
    except BrokenPipeError:
        raise SystemExit(f"FFmpeg could not write {destination}") from None


def play_terminal(draw):
    if not sys.stdout.isatty():
        raise SystemExit("Use an interactive terminal for --terminal.")
    size = shutil.get_terminal_size()
    if size.columns < COLS or size.lines <= ROWS:
        raise SystemExit(f"Resize the terminal to at least {COLS} columns by {ROWS + 1} rows.")
    print("\x1b[?25l\x1b[2J", end="", flush=True)
    start = time.monotonic()
    try:
        while True:
            tick = time.monotonic()
            phase = ((tick - start) / DURATION) % 1
            print("\x1b[H" + text_frame(*draw(phase), ansi=True), end="", flush=True)
            time.sleep(max(0, 1 / FPS - (time.monotonic() - tick)))
    except KeyboardInterrupt:
        pass
    finally:
        print("\x1b[0m\x1b[?25h")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scene", choices=CATALOG)
    parser.add_argument("--at", type=float, help="Time in seconds for PNG or text output")
    parser.add_argument("--png", type=Path, help="Write a still image")
    parser.add_argument("--text", type=Path, help="Write one plain ASCII frame")
    parser.add_argument("--video", type=Path, help="Render the whole loop to MP4")
    parser.add_argument("--terminal", action="store_true", help="Play in a truecolor terminal")
    args = parser.parse_args()
    scene = import_module("works." + args.scene.replace("-", "_"))
    captions = getattr(scene, "captions", None)

    def draw(phase):
        return scene.draw(phase), captions(phase) if captions else ()

    phase = args.at / DURATION % 1 if args.at is not None else CATALOG[args.scene]["poster"]

    if args.png or args.text or not (args.video or args.terminal):
        source = draw(phase)
        if args.png:
            image_frame(*source).save(args.png, optimize=True)
        if args.text:
            args.text.write_text(text_frame(*source) + "\n", encoding="ascii")
        if not (args.png or args.text or args.video or args.terminal):
            print(text_frame(*source))
    if args.video:
        write_video(args.video, draw)
    if args.terminal:
        play_terminal(draw)


if __name__ == "__main__":
    main()
