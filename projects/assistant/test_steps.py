"""Exercise the visible learning stages with local fixtures only."""
import unittest
from unittest.mock import patch
import steps


class StageTests(unittest.TestCase):
    def test_first_ten_stages(self):
        expected = [
            "Ready", "Topic: allow attempts", "allow attempts", steps.RULE,
            "allow · attempts · 1 · through · 3 · inclusive",
            "turn 2: ('R1', 'allow attempts 1 through 3 inclusive')", steps.RULE,
            '["R1", "allow attempts 1 through 3 inclusive"]',
            "boundary: read, test", "[R1] " + steps.RULE
        ]
        for index, result in enumerate(expected, 1):
            with self.subTest(stage=index):
                self.assertEqual(steps.STAGES[index](), result)

    def test_missing_capability(self):
        with patch.dict(steps.core.SKILL, needs={"write"}):
            with self.assertRaises(PermissionError):
                steps.stage09()

    def test_stale_evidence(self):
        with patch.object(steps, "stage08", return_value='["R1","changed"]'):
            with self.assertRaises(ValueError):
                steps.stage10()

    def test_stages_eleven_to_sixteen(self):
        self.assertEqual(steps.stage11(), "[R1] " + steps.RULE)
        self.assertEqual(steps.stage12(), "review 3")
        self.assertEqual(steps.stage13(), "[('allow', 1)]")
        self.assertIn("-    return 1 <= n < 3\n+    return 1 <= n <= 3", steps.stage14())
        self.assertEqual(steps.stage15(), "candidate 4: False, candidate 3: True")
        self.assertEqual(steps.stage16(), "4: 4\n3: ok")

    def test_only_the_approved_fixture_passes(self):
        self.assertTrue(steps.stage17().endswith("diff\nreview"))
        self.assertTrue(steps.stage18().endswith("diff → approval\npassed"))
        self.assertTrue(steps.stage17().endswith("diff\nreview"))


if __name__ == "__main__":
    unittest.main()
