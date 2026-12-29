import unittest
from unittest.mock import patch
from agent import answer
from tools import search


class LibraryTests(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(answer(" 周日还书 "), "【R1】周末可自助还书")
        self.assertEqual(answer("补卡"), "【R3】补卡请到前台")
        self.assertEqual(answer("周末补卡"), "暂无资料")
        self.assertEqual(answer("夜间还书"), "请按支持的主题提问")

    def test_visibility(self):
        self.assertEqual(search(("值班表",)), [])
        self.assertEqual(answer("值班表"), "暂无资料")
        self.assertEqual(search(()), [])

    def test_limits(self):
        with patch("agent.search", wraps=search) as tool:
            self.assertEqual(answer("还书", 0), "没有查询额度")
            tool.assert_not_called()
            answer("还书", 5)
            tool.assert_called_once_with(("还书",))

    def test_requests(self):
        def bad(q):
            return {"name": "edit", "topic": q}
        self.assertEqual(answer("还书", decide=bad), "拒绝请求")
        def extra(q):
            return {"name": "search", "topic": q, "scope": "内部"}
        self.assertEqual(answer("还书", decide=extra), "拒绝请求")
        def wrong(q):
            return {"name": "search", "topic": "补卡"}
        self.assertEqual(answer("还书", decide=wrong), "请求偏离原问题")

    def test_conflict(self):
        rows = (("R1", "公开", "周末还书"), ("R4", "公开", "周末暂停还书"))
        with patch("tools.ROWS", rows):
            self.assertEqual(answer("周末还书"), "请核对版本")


if __name__ == "__main__":
    unittest.main()
