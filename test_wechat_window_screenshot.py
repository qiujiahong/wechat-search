import unittest
from unittest.mock import call, patch

from wechat_window_screenshot import (
    RESULT_MOUSE_X,
    RESULT_MOUSE_Y,
    SEARCH_KEYWORD,
    click_mouse,
    click_search_result,
    move_mouse_to_target,
    search_keyword,
)


class WeChatAutomationTests(unittest.TestCase):
    @patch("wechat_window_screenshot.pyautogui.moveTo")
    def test_move_mouse_to_target_moves_to_requested_coordinates(self, move_to) -> None:
        move_mouse_to_target()
        move_to.assert_called_once_with(50, 400)

    @patch("wechat_window_screenshot.pyautogui.click")
    def test_click_mouse_left_clicks(self, click) -> None:
        click_mouse()
        click.assert_called_once_with(button="left")

    @patch("wechat_window_screenshot.pyautogui.press")
    @patch("wechat_window_screenshot.pyautogui.hotkey")
    @patch("wechat_window_screenshot.pyautogui.click")
    @patch("wechat_window_screenshot.pyautogui.moveTo")
    @patch("wechat_window_screenshot.subprocess.run")
    def test_search_keyword_moves_clicks_pastes_and_presses_enter(
        self, run, move_to, click, hotkey, press
    ) -> None:
        search_keyword()

        move_to.assert_called_once_with(1013, 460)
        click.assert_called_once_with(button="left")
        run.assert_called_once_with(["pbcopy"], input=SEARCH_KEYWORD, text=True, check=True)
        hotkey.assert_called_once_with("command", "v")
        press.assert_called_once_with("enter")

    @patch("wechat_window_screenshot.pyautogui.click")
    @patch("wechat_window_screenshot.pyautogui.moveTo")
    @patch("wechat_window_screenshot.time.sleep")
    def test_click_search_result_waits_then_clicks_target(self, sleep, move_to, click) -> None:
        click_search_result()

        sleep.assert_called_once_with(5)
        move_to.assert_called_once_with(RESULT_MOUSE_X, RESULT_MOUSE_Y)
        click.assert_called_once_with(button="left")


if __name__ == "__main__":
    unittest.main()
