# WeChat Search Automation

Small macOS automation scripts for driving WeChat with Python and `pyautogui`.

## Setup

Create and activate a virtual environment, then install the Python dependencies used by the scripts:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pyautogui pyobjc-framework-Quartz pillow
```

macOS must allow the app running the script, such as Visual Studio Code or Terminal, to control the computer:

System Settings > Privacy & Security > Accessibility

## Usage

Run the WeChat automation workflow:

```bash
.venv/bin/python wechat_window_screenshot.py
```

分辨率：（2560，1440）The script opens WeChat, maximizes the window, clicks `(50, 400)`, searches for `金融+ai`, waits 5 seconds, then clicks `(966, 189)`.

Use the mouse coordinate tracker to tune click positions:

```bash
.venv/bin/python mouse_position_tracker.py
```

Move the mouse and read the live `left` and `top` coordinates in the terminal. Press `Ctrl+C` to stop.

## Tests

```bash
.venv/bin/python -m unittest
```
