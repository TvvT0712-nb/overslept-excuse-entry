import unittest

import main


class TestEntry(unittest.TestCase):
    def test_all_candidates_valid(self):
        for line, *_ in main.CANDIDATES:
            self.assertEqual(line.strip(), line)
            self.assertNotIn("\n", line)
            self.assertTrue(1 <= len(line) <= 120)

    def test_pick_is_highest_scored(self):
        best = max(main.score(c) for c in main.CANDIDATES)
        picked = [c for c in main.CANDIDATES if c[0] == main.pick()]
        self.assertEqual(len(picked), 1)
        self.assertEqual(main.score(picked[0]), best)

    def test_no_crowded_mechanisms(self):
        banned = ("alarm", "snooze", "blanket", "cat ", "pillow",
                  "union", "custody", "dream", "hostage")
        for line, *_ in main.CANDIDATES:
            for word in banned:
                self.assertNotIn(word, line.lower())

    def test_pick_length(self):
        self.assertLessEqual(len(main.pick()), 120)


if __name__ == "__main__":
    unittest.main()
