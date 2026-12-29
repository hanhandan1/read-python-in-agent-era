[English](../en/appendix/sources.md) · [全书目录](../SUMMARY.md)

# 怎样继续查证

[返回目录](../SUMMARY.md)

读到陌生方法先查所属对象，再查调用签名、返回值、异常和示例。框架文档会更新，复现实验以[已验证版本](../frameworks/requirements.txt)为线索。以下为外部参考，打开需要联网，正文和离线阅读器不依赖这些链接。

| 对照范围 | 推荐查阅 | 带着哪个问题读 |
|---|---|---|
| 001～042 | [Python 3.13 中文教程](https://docs.python.org/zh-cn/3.13/tutorial/) · [表达式](https://docs.python.org/zh-cn/3.13/reference/expressions.html) · [内置类型](https://docs.python.org/zh-cn/3.13/library/stdtypes.html) | 操作的结果与类型是什么，何时短路？ |
| 043～063 | [数据模型](https://docs.python.org/zh-cn/3.13/reference/datamodel.html) · [类型标注](https://docs.python.org/zh-cn/3.13/library/typing.html) · [数据类](https://docs.python.org/zh-cn/3.13/library/dataclasses.html) | 哪些行为由解释器实现，哪些交给类型检查器？ |
| 064～084 | [导入系统](https://docs.python.org/zh-cn/3.13/reference/import.html) · [标准库](https://docs.python.org/zh-cn/3.13/library/) · [SQLite](https://docs.python.org/zh-cn/3.13/library/sqlite3.html) | 导入、序列化和事务的边界分别在哪里？ |
| 085～091 | [线程和进程池](https://docs.python.org/3.13/library/concurrent.futures.html) · [协程与任务](https://docs.python.org/zh-cn/3.13/library/asyncio-task.html) · [pickle](https://docs.python.org/3.13/library/pickle.html) | 哪些工作会交错？只反序列化可信数据。 |
| 092～112 | [函数调用](https://developers.openai.com/api/docs/guides/function-calling) · [嵌入](https://developers.openai.com/api/docs/guides/embeddings) · [MCP 架构](https://modelcontextprotocol.io/docs/learn/architecture) · [工具协议 2025-06-18](https://modelcontextprotocol.io/specification/2025-06-18/server/tools) | 哪些字段属于协议？工具由谁执行？书里的简化演算省略了哪些环节？ |
| 113～126 | [异常回溯](https://docs.python.org/zh-cn/3.13/library/traceback.html) · [单元测试](https://docs.python.org/zh-cn/3.13/library/unittest.html) · [缓存与装饰器](https://docs.python.org/zh-cn/3.13/library/functools.html) | 测试覆盖了哪一条路径？ |
| 框架实验 | [Pydantic](https://docs.pydantic.dev/latest/concepts/models/) · [FastAPI](https://fastapi.tiangolo.com/tutorial/body/) · [HTTPX](https://www.python-httpx.org/quickstart/) · [Requests](https://requests.readthedocs.io/en/latest/user/quickstart/) · [SQLAlchemy](https://docs.sqlalchemy.org/en/20/orm/quickstart.html) | 请求何时真正发送，校验和持久化分别在哪里发生？ |

## 127–158 · 工程实践

[MCP](https://modelcontextprotocol.io/specification/2025-06-18/server/tools) · [OpenAI](https://developers.openai.com/api/docs/guides/function-calling) · [Anthropic](https://docs.anthropic.com/) · [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) · [Agents SDK](https://openai.github.io/openai-agents-python/) · [PyTorch](https://pytorch.org/docs/stable/) · [Packaging](https://packaging.python.org/) · [Playwright](https://playwright.dev/python/) · [pytest](https://docs.pytest.org/) · [TypeScript](https://www.typescriptlang.org/docs/)
