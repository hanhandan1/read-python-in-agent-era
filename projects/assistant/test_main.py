from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
import unittest
from main import SOURCE, candidate, check, run, request_model
from types import SimpleNamespace
from unittest.mock import MagicMock, patch


class RepairTests(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual(check(SOURCE), (False, "3"))
        self.assertEqual(check(candidate(4)), (False, "4"))
        self.assertEqual(check(candidate(3)), (True, "ok"))

    def test_authorization(self):
        self.assertEqual(run("allow")[0], "review")
        self.assertEqual(run("allow", ("rule.py", SOURCE, candidate(4)))[0], "review")
        self.assertEqual(run("allow", ("rule.py", SOURCE, candidate(3)))[0], "passed")

    def test_evidence_and_budget(self):
        self.assertEqual(run("unknown")[0], "blocked")
        self.assertEqual(run("allow", lookup=lambda _: ["R1", "changed"])[0], "blocked")
        self.assertEqual(run("allow", budget=3)[0], "limit")

    def test_model_boundary(self):
        self.assertEqual(run("allow", propose=lambda _: 3)[0], "review")
        with self.assertRaises(ValueError):
            run("allow", propose=lambda _: 99)

    def test_memory_does_not_grant_approval(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "memory.db"
            run("allow", ("rule.py", SOURCE, candidate(3)), memory=path)
            verdict, events = run("allow", memory=path)
            self.assertEqual(verdict, "review")
            self.assertEqual([v[0] for k, v in events if k == "test"], [3])

    def test_provider_adapter_offline(self):
        factory = MagicMock()
        client = factory.return_value.__enter__.return_value
        client.responses.create.return_value = SimpleNamespace(output_text=" 3 ")
        fake = SimpleNamespace(OpenAI=factory)
        with patch.dict("sys.modules", {"openai": fake}):
            self.assertEqual(request_model("fixture", "demo"), 3)
        client.responses.create.assert_called_once_with(model="demo", input="fixture")

    def test_audit(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "state.db"
            verdict, events = run("allow", memory=path)
            db = sqlite3.connect(path)
            try:
                self.assertEqual(db.execute("SELECT count(*) FROM history").fetchone()[0], len(events))
            finally:
                db.close()


if __name__ == "__main__":
    unittest.main()
