import unittest

from wechat_window_screenshot import is_main_wechat_window


class WeChatWindowDetectionTests(unittest.TestCase):
    def test_empty_titled_wechat_window_is_main_window(self) -> None:
        window = {
            "kCGWindowOwnerName": "微信",
            "kCGWindowName": "",
            "kCGWindowBounds": {"Width": 2560, "Height": 1296},
            "kCGWindowLayer": 0,
        }

        self.assertTrue(is_main_wechat_window(window))


if __name__ == "__main__":
    unittest.main()
