from __future__ import annotations

import subprocess
import sys
import time

import pyautogui


APP_BUNDLE_ID = "com.tencent.xinWeChat"
TARGET_MOUSE_X = 50
TARGET_MOUSE_Y = 400
SEARCH_MOUSE_X = 1013
SEARCH_MOUSE_Y = 460
SEARCH_KEYWORD = "金融+ai"
RESULT_MOUSE_X = 966
RESULT_MOUSE_Y = 189
RESULT_WAIT_SECONDS = 5


def run_osascript(*scripts: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    command = ["osascript"]
    for script in scripts:
        command.extend(["-e", script])
    result = subprocess.run(command, check=False, text=True, capture_output=True)
    if check and result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        detail = f": {detail}" if detail else ""
        raise RuntimeError(f"AppleScript failed with exit code {result.returncode}{detail}")
    return result


def open_wechat() -> None:
    subprocess.run(["open", "-b", APP_BUNDLE_ID], check=True)
    run_osascript(
        f'tell application id "{APP_BUNDLE_ID}" to activate',
        f'''
        tell application "System Events"
            set matches to application processes whose bundle identifier is "{APP_BUNDLE_ID}"
            if (count of matches) = 0 then error "WeChat process is not running."
            set wechatProc to item 1 of matches
            set visible of wechatProc to true
            set frontmost of wechatProc to true
        end tell
        ''',
    )


def maximize_wechat_window() -> None:
    screen_width, screen_height = pyautogui.size()
    top_padding = 24
    result = run_osascript(
        f'''
        tell application "System Events"
            set matches to application processes whose bundle identifier is "{APP_BUNDLE_ID}"
            if (count of matches) = 0 then error "WeChat process is not running."
            set wechatProc to item 1 of matches
            set visible of wechatProc to true
            set frontmost of wechatProc to true

            repeat with win in windows of wechatProc
                try
                    set value of attribute "AXMinimized" of win to false
                    set position of win to {{0, {top_padding}}}
                    set size of win to {{{screen_width}, {screen_height - top_padding}}}
                    perform action "AXRaise" of win
                end try
            end repeat
        end tell
        ''',
        check=False,
    )
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        detail = f" macOS said: {detail}" if detail else ""
        raise RuntimeError(
            "Could not maximize the WeChat window through macOS Accessibility."
            f"{detail} Make sure the app running this script has Accessibility permission."
        )


def move_mouse_to_target() -> None:
    pyautogui.moveTo(TARGET_MOUSE_X, TARGET_MOUSE_Y)


def click_mouse() -> None:
    pyautogui.click(button="left")


def paste_text(text: str) -> None:
    subprocess.run(["pbcopy"], input=text, text=True, check=True)
    pyautogui.hotkey("command", "v")


def search_keyword() -> None:
    pyautogui.moveTo(SEARCH_MOUSE_X, SEARCH_MOUSE_Y)
    pyautogui.click(button="left")
    paste_text(SEARCH_KEYWORD)
    pyautogui.press("enter")


def click_search_result() -> None:
    time.sleep(RESULT_WAIT_SECONDS)
    pyautogui.moveTo(RESULT_MOUSE_X, RESULT_MOUSE_Y)
    pyautogui.click(button="left")


def main() -> int:
    pyautogui.FAILSAFE = False
    open_wechat()
    maximize_wechat_window()
    move_mouse_to_target()
    click_mouse()
    search_keyword()
    click_search_result()
    print("action=open_maximize_move_click_search_click_result")
    print(f"mouse=({TARGET_MOUSE_X}, {TARGET_MOUSE_Y})")
    print(f"search_mouse=({SEARCH_MOUSE_X}, {SEARCH_MOUSE_Y})")
    print(f"result_mouse=({RESULT_MOUSE_X}, {RESULT_MOUSE_Y})")
    print(f"keyword={SEARCH_KEYWORD}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"error={exc}", file=sys.stderr)
        raise SystemExit(1)

# cd "/Users/jgdt/Documents/New project 4"  & .venv/bin/python mouse_position_tracker.py
