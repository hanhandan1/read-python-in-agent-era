import unittest
from unittest.mock import patch
from agent import answer
from tools import search


class LibraryTests(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(answer(" Sunday return "), "[R1]weekend self-service returns")
        self.assertEqual(answer("replacement"), "[R3]replacement at front desk")
        self.assertEqual(answer("weekend replacement"), "no evidence")
        self.assertEqual(answer("night return"), "please use a supported topic")

    def test_visibility(self):
        self.assertEqual(search(("roster",)), [])
        self.assertEqual(answer("roster"), "no evidence")
        self.assertEqual(search(()), [])

    def test_limits(self):
        with patch("agent.search", wraps=search) as tool:
            self.assertEqual(answer("return", 0), "no search budget")
            tool.assert_not_called()
            answer("return", 5)
            tool.assert_called_once_with(("return",))

    def test_requests(self):
        def bad(q):
            return {"name": "edit", "topic": q}
        self.assertEqual(answer("return", decide=bad), "request denied")
        def extra(q):
            return {"name": "search", "topic": q, "scope": "internal"}
        self.assertEqual(answer("return", decide=extra), "request denied")
        def wrong(q):
            return {"name": "search", "topic": "replacement"}
        self.assertEqual(answer("return", decide=wrong), "topic mismatch")

    def test_conflict(self):
        rows = (("R1", "public", "weekend return"), ("R4", "public", "weekend returns paused"))
        with patch("tools.ROWS", rows):
            self.assertEqual(answer("weekend return"), "check versions")


if __name__ == "__main__":
    unittest.main()
