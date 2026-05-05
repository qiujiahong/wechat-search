import unittest
from unittest.mock import patch

from wechat_window_screenshot import click_mouse, move_mouse_to_target


class WeChatAutomationTests(unittest.TestCase):
    @patch("wechat_window_screenshot.pyautogui.moveTo")
    def test_move_mouse_to_target_moves_to_requested_coordinates(self, move_to) -> None:
        move_mouse_to_target()
        move_to.assert_called_once_with(50, 400)

    @patch("wechat_window_screenshot.pyautogui.click")
    def test_click_mouse_left_clicks(self, click) -> None:
        click_mouse()
        click.assert_called_once_with(button="left")


if __name__ == "__main__":
    unittest.main()
