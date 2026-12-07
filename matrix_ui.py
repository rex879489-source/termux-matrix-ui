#!/data/data/com.termux/files/usr/bin/env python3
import curses
import random
import time
import os

CHARS = "ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄﾅﾆﾇﾈﾉﾊﾋﾌﾍﾎﾏﾐﾑﾒﾓﾔﾕﾖﾗﾘﾙﾚﾛﾜﾝ0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ@#$%&*"

def main(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.timeout(50)

    curses.start_color()
    curses.use_default_colors()
    # Color pairs: 1 = Bright White Head, 2 = Bright Green, 3 = Dim Green, 4 = UI Bar
    curses.init_pair(1, curses.COLOR_WHITE, -1)
    curses.init_pair(2, curses.COLOR_GREEN, -1)
    curses.init_pair(3, curses.COLOR_GREEN, -1)
    curses.init_pair(4, curses.COLOR_BLACK, curses.COLOR_GREEN)

    rows, cols = stdscr.getmaxyx()
    drops = [random.randint(-rows, 0) for _ in range(cols)]
    speeds = [random.choice([1, 1, 2]) for _ in range(cols)]
    lengths = [random.randint(6, max(8, rows // 2)) for _ in range(cols)]

    speed_delay = 0.05
    paused = False

    while True:
        key = stdscr.getch()
        if key in (ord('q'), ord('Q'), 27):  # q or ESC to quit
            break
        elif key == ord(' '):  # Space to pause/resume
            paused = not paused
        elif key in (ord('+'), ord('=')):  # Faster
            speed_delay = max(0.01, speed_delay - 0.01)
        elif key in (ord('-'), ord('_')):  # Slower
            speed_delay = min(0.20, speed_delay + 0.01)

        new_rows, new_cols = stdscr.getmaxyx()
        if (new_rows, new_cols) != (rows, cols):
            rows, cols = new_rows, new_cols
            stdscr.clear()
            drops = [random.randint(-rows, 0) for _ in range(cols)]
            speeds = [random.choice([1, 1, 2]) for _ in range(cols)]
            lengths = [random.randint(6, max(8, rows // 2)) for _ in range(cols)]

        if not paused:
            for i in range(cols - 1):
                head_y = drops[i]
                tail_y = head_y - lengths[i]

                # Draw glowing white head
                if 0 <= head_y < rows - 1:
                    stdscr.addstr(head_y, i, random.choice(CHARS), curses.color_pair(1) | curses.A_BOLD)

                # Turn previous head into bright green
                if 0 <= head_y - 1 < rows - 1:
                    stdscr.addstr(head_y - 1, i, random.choice(CHARS), curses.color_pair(2) | curses.A_BOLD)

                # Dim the middle trail
                mid_y = head_y - (lengths[i] // 2)
                if 0 <= mid_y < rows - 1:
                    stdscr.addstr(mid_y, i, random.choice(CHARS), curses.color_pair(3) | curses.A_DIM)

                # Erase the tail
                if 0 <= tail_y < rows - 1:
                    stdscr.addstr(tail_y, i, " ")

                drops[i] += speeds[i]
                if tail_y > rows:
                    drops[i] = random.randint(-15, 0)
                    lengths[i] = random.randint(6, max(8, rows // 2))

        # Draw Bottom Status UI Bar
        status = "PAUSED" if paused else "ACTIVE"
        fps = int(1 / speed_delay)
        ui_text = f" [MATRIX-UI] STATUS: {status} | FPS: {fps} | [SPACE] Pause  [+/-] Speed  [Q] Quit "
        ui_padded = ui_text.ljust(cols - 1)[:cols - 1]
        try:
            stdscr.addstr(rows - 1, 0, ui_padded, curses.color_pair(4) | curses.A_BOLD)
        except curses.error:
            pass

        stdscr.refresh()
        time.sleep(speed_delay)

if __name__ == "__main__":
    try:
        curses.wrapper(main)
    except KeyboardInterrupt:
        pass
