import unittest

from tests.support import load

m = load("ch07_08_meeting_rooms")
ROOMS = ["min_meeting_rooms", "min_meeting_rooms_heap"]


class TestCanAttendAll(unittest.TestCase):
    def test_cases(self):
        cases = [
            ([[0, 30], [5, 10], [15, 20]], False),
            ([[7, 10], [2, 4]], True),
            ([[1, 5], [5, 10]], True),
            ([[5, 10], [0, 3]], True),
            ([[1, 3], [2, 4]], False),
            ([], True),
            ([[1, 2]], True),
        ]
        for meetings, want in cases:
            with self.subTest(func="can_attend_all", meetings=meetings):
                self.assertIs(m.can_attend_all(meetings), want)


class TestMinMeetingRooms(unittest.TestCase):
    def test_cases(self):
        cases = [
            ([[0, 30], [5, 10], [15, 20]], 2),
            ([[7, 10], [2, 4]], 1),
            ([[1, 5], [5, 10]], 1),
            ([[5, 10], [0, 3]], 1),
            ([[1, 10], [2, 9], [3, 8]], 3),
            ([[1, 10], [2, 3], [4, 5], [6, 7]], 2),
            ([], 0),
            ([[1, 2]], 1),
        ]
        for name in ROOMS:
            for meetings, want in cases:
                with self.subTest(func=name, meetings=meetings):
                    self.assertEqual(getattr(m, name)(meetings), want)


if __name__ == "__main__":
    unittest.main()
