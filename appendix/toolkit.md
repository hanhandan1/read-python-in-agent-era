[English](../en/appendix/toolkit.md) · [目录](../SUMMARY.md)

# 沿着任务读库与源码

[动手读代码 · 1.2](../appendix/studio.md)

先运行对应章节的标准库例子，再去看第三方实现。这里是选型与追踪指南，列出的工具不需要一起安装。

[五个可运行的框架实验](frameworks.md)

## 看进程与文件

`os` · `sys` · `pathlib` · `subprocess` · `psutil`

先写出工作目录与参数列表。sys.executable 选解释器，subprocess.run 返回退出状态。用 psutil 区分进程 CPU 时间与等待，用 pathlib 明确路径，再检查 os 提供的环境。

[129 Linux 管道与进程退出码](../book/129%20Linux%20%E7%AE%A1%E9%81%93%E4%B8%8E%E8%BF%9B%E7%A8%8B%E9%80%80%E5%87%BA%E7%A0%81.md)

## 命令行

`argparse` · `rich` · `typer`

先让解析器把命令行变成字段，再在业务函数外用 Rich 显示结果。Typer 根据签名声明命令。用空列表测试默认值，确认报错时退出状态非零。

[130 把脚本变成命令行问答](../book/130%20%E6%8A%8A%E8%84%9A%E6%9C%AC%E5%8F%98%E6%88%90%E5%91%BD%E4%BB%A4%E8%A1%8C%E9%97%AE%E7%AD%94.md)

## 从签名读到生命周期

`inspect` · `importlib` · `functools` · `contextlib` · `abc` · `typing` · `dataclasses` · `enum`

用 importlib.metadata 找分发版本，inspect.signature 查绑定，检查 functools.wraps 保留的 __wrapped__。用 abc 声明要求、typing 标明约定、dataclasses 存字段、enum 限定状态。沿 contextlib 查异常时谁清理。

[133 inspect 与调用签名](../book/133%20inspect%20%E4%B8%8E%E8%B0%83%E7%94%A8%E7%AD%BE%E5%90%8D.md)

## 配置进入程序

`pydantic` · `pydantic-settings` · `python-dotenv` · `PyYAML` · `jsonschema`

对照五库实验。用 dotenv_values 取本地键值，yaml.safe_load 读可信配置文件，BaseSettings 汇总来源。故意输入字符串 3 和整数 11，对比严格类型与范围错误。外部 JSON 契约用 jsonschema.validate，留意 required 缺失时的行为。

[134 虚拟环境与依赖约束](../book/134%20%E8%99%9A%E6%8B%9F%E7%8E%AF%E5%A2%83%E4%B8%8E%E4%BE%9D%E8%B5%96%E7%BA%A6%E6%9D%9F.md)

## 网络边界

`json` · `re` · `fastapi` · `uvicorn` · `requests` · `httpx` · `websockets`

先跟路由装饰器到参数模型，再看 Uvicorn 把 ASGI 请求交给应用。Requests 适合同步调用，HTTPX 可注入模拟传输。WebSocket 是双向消息通道。用 json 解析对象，正则 re 只提取约定格式的短字段。

[136 流式 API 与消息边界](../book/136%20%E6%B5%81%E5%BC%8F%20API%20%E4%B8%8E%E6%B6%88%E6%81%AF%E8%BE%B9%E7%95%8C.md)

## 存储边界

`sqlite3` · `sqlalchemy` · `alembic` · `redis` · `aiosqlite` · `asyncpg` · `pymongo`

先做事务实验，再把 SQLAlchemy 的 Session 和事务分开读。Alembic 管表结构版本。追踪 aiosqlite 或 asyncpg 在何处等待。Redis 的过期键适合短期状态，PyMongo 按文档查询。逐个测试重复提交和断线重读。

[137 唯一约束与重复写入](../book/137%20%E5%94%AF%E4%B8%80%E7%BA%A6%E6%9D%9F%E4%B8%8E%E9%87%8D%E5%A4%8D%E5%86%99%E5%85%A5.md)

## 本地推理

`numpy` · `pandas` · `torch` · `transformers` · `llama-cpp-python` · `safetensors`

先用列表验算，再用 NumPy 检查形状。用 pandas 按问题编号对齐评测。看 PyTorch 张量所在设备，区分模型 eval 模式与禁用梯度。Transformers 把分词器和模型分开加载。safetensors 存张量，llama-cpp-python 可用兼容的本地 GGUF 权重。

[139 本地推理与输出投影](../book/139%20%E6%9C%AC%E5%9C%B0%E6%8E%A8%E7%90%86%E4%B8%8E%E8%BE%93%E5%87%BA%E6%8A%95%E5%BD%B1.md)

## 模型接入

`openai` · `anthropic` · `litellm` · `tiktoken`

先用固定响应测试适配器。沿 OpenAI 的 responses.create 追请求，沿 Anthropic 的 messages.create 追内容块。LiteLLM 可集中适配多个供应商，仍须核对工具调用与停止字段。tiktoken 的编码须与模型匹配，勿拿字符数预估精确账单。

[140 模型 SDK 的响应适配](../book/140%20%E6%A8%A1%E5%9E%8B%20SDK%20%E7%9A%84%E5%93%8D%E5%BA%94%E9%80%82%E9%85%8D.md)

## 并发和协议

`mcp` · `asyncio` · `concurrent.futures`

异步客户端应先 initialize，再 list_tools，按 inputSchema 验参后 call_tool。服务端先注册有清晰签名的工具。沿 async with 追关闭时机。若把阻塞任务送到线程池，取消等待不保证工作已经停下。

[144 MCP 客户端与服务端分工](../book/144%20MCP%20%E5%AE%A2%E6%88%B7%E7%AB%AF%E4%B8%8E%E6%9C%8D%E5%8A%A1%E7%AB%AF%E5%88%86%E5%B7%A5.md)

## 文档解析

`pypdf` · `python-docx` · `openpyxl` · `beautifulsoup4` · `markdown-it-py`

PDF 按页提取文字，Word 枚举段落，Excel 按工作表取行，HTML 用节点选择，Markdown 还原标题层级。每块附来源、页码或行号。扫描件没有文本层时记录缺失，不能把空块作为证据。

[146 向量检索与证据门槛](../book/146%20%E5%90%91%E9%87%8F%E6%A3%80%E7%B4%A2%E4%B8%8E%E8%AF%81%E6%8D%AE%E9%97%A8%E6%A7%9B.md)

## 检索组件

`sentence-transformers` · `faiss-cpu` · `chromadb` · `qdrant-client` · `rank-bm25` · `llama-index`

文档和问题用同一向量空间。对照 FAISS 的 search 返回的距离与行号，把行号映射回文档。Chroma 和 Qdrant 还可按元数据筛选。用 BM25 对照精确术语，LlamaIndex 串联载入和检索。保留零命中测试。

[146 向量检索与证据门槛](../book/146%20%E5%90%91%E9%87%8F%E6%A3%80%E7%B4%A2%E4%B8%8E%E8%AF%81%E6%8D%AE%E9%97%A8%E6%A7%9B.md)

## 框架阅读

`langchain` · `langgraph` · `openai-agents` · `pydantic-ai` · `crewai`

从 LangChain 的工具参数入手，到 LangGraph 找节点、边和字段归并器。Agents SDK 先看 Runner 的单次循环，再追工具结果和交接。用 Pydantic AI 核对结构化返回，CrewAI 对照角色和任务。比较每条失败路径由谁决定重试。

[148 从状态图读懂框架调度](../book/148%20%E4%BB%8E%E7%8A%B6%E6%80%81%E5%9B%BE%E8%AF%BB%E6%87%82%E6%A1%86%E6%9E%B6%E8%B0%83%E5%BA%A6.md)

## 自动化

`playwright` · `watchdog` · `Pillow` · `paramiko`

浏览器先定位再断言唯一。目录事件可能成批到达，用 watchdog 按路径合并。Pillow 核对图片尺寸，不把截图当作业务回执。Paramiko 属于远程连接边界，先核实目标和主机身份，本书不发起远程连接。

[149 浏览器操作与文件预演](../book/149%20%E6%B5%8F%E8%A7%88%E5%99%A8%E6%93%8D%E4%BD%9C%E4%B8%8E%E6%96%87%E4%BB%B6%E9%A2%84%E6%BC%94.md)

## 代码导航

`ast` · `tree-sitter` · `libcst` · `GitPython` · `ripgrep` · `LSP`

先用 ripgrep 缩小到少量文件。ast 看结构，Tree-sitter 支持增量语法树，LibCST 留住空白和注释，LSP 查定义和引用。GitPython 读取工作区差异时别漏掉未跟踪文件。

[150 用 AST 定位代码修改点](../book/150%20%E7%94%A8%20AST%20%E5%AE%9A%E4%BD%8D%E4%BB%A3%E7%A0%81%E4%BF%AE%E6%94%B9%E7%82%B9.md)

## 输入与授权

`cryptography` · `keyring` · `PyJWT` · `casbin` · `bandit` · `pip-audit` · `markupsafe` · `defusedxml`

密钥交系统凭据存储，密码学操作使用维护中的库。令牌核对签发者、受众、时限和允许算法。Casbin 处理主体、对象与动作策略。Bandit 看代码，pip-audit 看依赖。MarkupSafe 处理 HTML 文字输出，defusedxml 用于不受信的 XML。

[151 把审批绑定到具体改动](../book/151%20%E6%8A%8A%E5%AE%A1%E6%89%B9%E7%BB%91%E5%AE%9A%E5%88%B0%E5%85%B7%E4%BD%93%E6%94%B9%E5%8A%A8.md)

## 重试与时限

`tenacity` · `datetime` · `uuid`

用稳定 UUID 关联同一任务，时间点用带时区的 datetime。Tenacity 中分别找 retry、stop 和 wait。只重试可恢复异常，指数退避要有上限。用本地假时钟检验最后一次尝试与总时限。

[152 检查点与故障恢复](../book/152%20%E6%A3%80%E6%9F%A5%E7%82%B9%E4%B8%8E%E6%95%85%E9%9A%9C%E6%81%A2%E5%A4%8D.md)

## 测试和调试

`pytest` · `pytest-asyncio` · `pytest-cov` · `respx` · `ruff` · `mypy` · `debugpy` · `unittest`

参数化同一边界两侧的输入。pytest-asyncio 等待协程，respx 拦截 HTTPX，pytest-cov 提示未走的分支。Ruff 检查静态问题，mypy 查类型约定，debugpy 在本机断点观察实参。先用 unittest 保留可离线运行的回归测试。

[153 评测集与误放行](../book/153%20%E8%AF%84%E6%B5%8B%E9%9B%86%E4%B8%8E%E8%AF%AF%E6%94%BE%E8%A1%8C.md)

## 监控与运行

`logging` · `structlog` · `opentelemetry-sdk` · `docker` · `collections`

用 logging 设置级别，structlog 绑定任务号，OpenTelemetry 关联跨组件跨度。用 collections.Counter 聚合结果，排除提示词和密钥。Docker 镜像固定依赖，运行实例另配资源上限与健康检查。

[155 部署监控与尾部延迟](../book/155%20%E9%83%A8%E7%BD%B2%E7%9B%91%E6%8E%A7%E4%B8%8E%E5%B0%BE%E9%83%A8%E5%BB%B6%E8%BF%9F.md)

## 跟到安装的那一行

只在已信任的项目环境中做这一步。下面读取解释器自带的函数，换成框架公开入口就可以对照本机版本。内置扩展可能没有 Python 源文件。

```python
import inspect
from contextlib import contextmanager
print(inspect.signature(contextmanager))
print(inspect.getsourcefile(contextmanager))
```

沿调用点记录输入、失败分支和返回对象。给同一个工具准备正常、缺字段和超时三种样本，核对框架是否重复执行。


## 01 · 从工具声明追到真正调用

先读第 133 章。下面的实验需要另备兼容的 LangChain Core 环境。把普通函数包装成工具，先打印计数列表，再调用一次。两行结果应该分别是空列表，以及 4 和只含 book 的列表。若登记阶段已经有记录，先找提前求值的括号。

```python
from langchain_core.tools import tool

calls = []

@tool
def count(text: str) -> int:
    """Count characters in one label."""
    calls.append(text)
    return len(text)

print(calls)
print(count.invoke({"text": "book"}), calls)
```

源码追踪时，先看 type(count) 和 count.args_schema，再用 inspect.getsourcefile(type(count).invoke) 定位方法。从参数模型跟到调用实现，比较空字符串与缺少 text 两个样本。只有后者缺了字段。

## 02 · 用一个节点复核 LangGraph 的归并规则

第 148 章的 prior + delta 可以写进状态字段的元数据。下面需要兼容的 langgraph 环境。运行时先提供 read，节点只交回 test。预期结果按顺序包含两个事件。

```python
from operator import add
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    steps: Annotated[list[str], add]

def verify(state: State):
    return {"steps": ["test"]}

builder = StateGraph(State)
builder.add_node("verify", verify)
builder.add_edge(START, "verify")
builder.add_edge("verify", END)
app = builder.compile()
print(app.invoke({"steps": ["read"]})["steps"])
```

先找 StateGraph.add_node 把函数存到哪里的映射，再找 compile 返回的对象类型。读取 type(app).invoke 的源码，顺着流式执行入口查节点产出的增量。去掉 Annotated 中的 add 后，单节点写入会替换字段，预期只剩 test。

## 03 · 不调用模型也能跟踪 Runner

已安装兼容 openai-agents 的读者可运行下面的本地自省实验。它不创建模型客户端。先确认输出文件确实来自目标虚拟环境，再查进入循环和退出循环的分支。

```python
import inspect
from agents import Runner

entry = inspect.unwrap(Runner.run)
print(inspect.signature(entry))
print(inspect.getsourcefile(entry))
lines, first = inspect.getsourcelines(entry)
for number, line in enumerate(lines, first):
    if "await " in line or "return " in line:
        print(number, line.strip())
```

输出随安装版本变化。按行号回到源文件，若只看到委托就继续跟进被等待的函数。画出最终输出、工具返回后继续、交接给其他 Agent 和超出轮数四条路径。对照第 141 章，判断哪一步只是建议，哪一步会产生副作用。文本筛选也可能命中文档字符串，务必回到上下文。

## 04 · 把第 154 章移到 TypeScript 界面

浏览器和桌面 WebView 都可把服务回复当作未知输入。用类型收窄先排除空值和非对象，再校验编号和文本。这里保留旧视图作为无效事件的返回值。

```typescript
function accept(current: number, view: string, event: unknown): string {
  if (typeof event !== "object" || event === null) return view
  if (!("id" in event) || event.id !== current) return view
  if (!("text" in event) || typeof event.text !== "string") return view
  return event.text
}

let view = "loading"
view = accept(2, view, { id: 2, text: "new" })
view = accept(2, view, { id: 1, text: "old" })
console.log(view)
```

预期只打印 new。把第二个编号改成 2，两个事件都符合当前编号，最后得到 old。这暴露了同一请求内还要处理事件顺序的问题。将纯函数与界面分开测试，浏览器只把结果写入 textContent，桌面主进程另行检查权限。
