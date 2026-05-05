import unittest

from mouse_position_tracker import format_position


class MousePositionTrackerTests(unittest.TestCase):
    def test_format_position_uses_left_and_top_labels(self) -> None:
        self.assertEqual(format_position(50, 400), "left=50, top=400")


if __name__ == "__main__":
    unittest.main()
