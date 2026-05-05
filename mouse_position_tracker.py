from __future__ import annotations

import sys
import time

import pyautogui


POLL_INTERVAL_SECONDS = 0.05


def format_position(x: int, y: int) -> str:
    return f"left={x}, top={y}"


def track_mouse_position() -> None:
    print("Move the mouse to inspect coordinates. Press Ctrl+C to stop.")
    try:
        while True:
            x, y = pyautogui.position()
            sys.stdout.write("\r" + format_position(x, y) + " " * 20)
            sys.stdout.flush()
            time.sleep(POLL_INTERVAL_SECONDS)
    except KeyboardInterrupt:
        sys.stdout.write("\n")


def main() -> int:
    pyautogui.FAILSAFE = False
    track_mouse_position()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
