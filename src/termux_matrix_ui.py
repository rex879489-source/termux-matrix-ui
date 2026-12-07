#!/usr/bin/env python3
"""A tiny, dependency-free Matrix digital rain animation for Termux."""

import argparse
import random
import shutil
import signal
import sys
import time

try:
    import select
    import termios
    import tty
except ImportError:
    select = termios = tty = None

GREEN = "\033[32m"
BRIGHT = "\033[92m"
DIM = "\033[2;32m"
RESET = "\033[0m"
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"
CLEAR = "\033[2J"
HOME = "\033[H"


def parse_args():
    parser = argparse.ArgumentParser(
        description="Full-screen Matrix digital rain for Termux."
    )
    parser.add_argument(
        "--speed", type=float, default=0.075,
        help="seconds between frames (default: 0.075; smaller is faster)"
    )
    args = parser.parse_args()
    if args.speed <= 0:
        parser.error("--speed must be greater than zero")
    return args


def main():
    args = parse_args()
    if not sys.stdout.isatty() or not sys.stdin.isatty():
        print("Please run termux-matrix-ui inside a Termux terminal.")
        return 1

    old_settings = termios.tcgetattr(sys.stdin.fileno())
    running = True

    def stop(_signum=None, _frame=None):
        nonlocal running
        running = False

    signal.signal(signal.SIGINT, stop)
    signal.signal(signal.SIGTERM, stop)

    columns, rows = shutil.get_terminal_size((80, 24))
    height = max(1, rows)
    drops = [random.randrange(-height, 0) for _ in range(columns)]
    tails = [random.randint(5, 18) for _ in range(columns)]
    chars = "アァカサタナハマヤャラワン012345789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    try:
        tty.setcbreak(sys.stdin.fileno())
        sys.stdout.write(CLEAR + HIDE_CURSOR + HOME)
        sys.stdout.flush()

        while running:
            new_size = shutil.get_terminal_size((80, 24))
            if new_size.columns != columns or new_size.lines != rows:
                columns, rows = new_size
                height = max(1, rows)
                drops = [random.randrange(-height, 0) for _ in range(columns)]
                tails = [random.randint(5, 18) for _ in range(columns)]
                sys.stdout.write(CLEAR)

            # Poll keyboard without blocking the animation.
            ready, _, _ = select.select([sys.stdin], [], [], 0)
            if ready:
                key = sys.stdin.read(1).lower()
                if key == "q":
                    break

            frame = ["" for _ in range(rows)]
            for x in range(columns):
                y = drops[x]
                if 0 <= y < rows:
                    frame[y] = BRIGHT + random.choice(chars) + RESET
                for trail in range(1, tails[x] + 1):
                    ty = y - trail
                    if 0 <= ty < rows and not frame[ty]:
                        shade = GREEN if trail < 4 else DIM
                        frame[ty] = shade + random.choice(chars) + RESET

                drops[x] += 1
                if drops[x] - tails[x] > rows and random.random() < 0.08:
                    drops[x] = random.randint(-rows, 0)
                    tails[x] = random.randint(5, 18)

            # Draw only occupied cells; blank cells erase previous characters.
            output = [HOME]
            for y in range(rows):
                line = []
                for x in range(columns):
                    line.append(frame[y][x] if frame[y][x] else " ")
                output.append("".join(line) + "\033[K")
                if y < rows - 1:
                    output.append("\n")
            sys.stdout.write("".join(output))
            sys.stdout.flush()
            time.sleep(args.speed)

    finally:
        termios.tcsetattr(sys.stdin.fileno(), termios.TCSADRAIN, old_settings)
        sys.stdout.write(RESET + SHOW_CURSOR + "\033[0m\n")
        sys.stdout.flush()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
