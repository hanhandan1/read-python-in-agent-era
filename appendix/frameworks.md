[English](../en/appendix/frameworks.md) · [全书目录](../SUMMARY.md)

# 框架阅读实验室 · 跟着一条查书请求读五个库

假设 Agent 交来一个查书项目。读者要看第三条笔记，程序打算校验编号、找到路由、向资料库查询，再把记录交还。你搜到了五个库名。哪个地方决定字符串能不能当编号？看到 `.get` 就表示连了网吗？到底是哪行把查询送进了数据库？

下面是五个独立的观察实验。每次只复制一段完整的 Python 代码到一个新脚本中，使用安装了相应依赖的项目环境运行。HTTPX 和 Requests 是两种客户端方案，可以选读其中一种。所有实验都能在依赖就绪后离线运行，不要求密钥，不监听端口，也不写入真实数据库。

| 实验 | 需要的额外依赖 | 对照正文 | 本次追踪的边界 |
|---|---|---|---|
| 01 · Pydantic | `pydantic>=2,<3` | 第 57、63 章 | 原始字典何时成为通过校验的对象 |
| 02 · FastAPI | `fastapi>=0.115,<1`，搭配 Pydantic 2 | 第 54、82 章 | 方法、地址与函数参数在哪里关联 |
| 03 · HTTPX | `httpx>=0.27,<1` | 第 48、55、80 章 | 请求从哪里发出，响应由谁提供 |
| 04 · Requests | `requests>=2.31,<3` | 第 78、79 章 | 会话默认设置何时被写入请求 |
| 05 · SQLAlchemy | `SQLAlchemy>=2,<3` | 第 83、84 章 | 查询对象何时变成真正的查询 |

这些范围用于选择教程涉及的接口系列。维护已有项目时，先看它自己的依赖清单与锁定版本。若出现 `ModuleNotFoundError`，检查运行脚本的解释器与安装依赖的环境是否一致，另请避开 `requests.py`、`httpx.py` 等会遮住库名的脚本名。

## 01 · Pydantic v2 为什么允许这个数字，却拒绝另一个？

收到工具参数时，最先要确定调用方允许哪些形式。表单里的页数通常来自文本，程序内部传入的计数却可能要求原生整数。普通注解只写下期望。Pydantic 读取模型声明，建立校验规则，再在加载输入时执行它们。我们把同一份字典分别交给一般模式和严格模式，看看两扇门的差别。

```python
from pydantic import BaseModel, Field, ValidationError
class Query(BaseModel):
    page: int = Field(ge=1, le=10)
for value in ["3", 3, 11]:
    for strict in [False, True]:
        try:
            item = Query.model_validate({"page": value}, strict=strict)
        except ValidationError as exc:
            print(repr(value), strict, "拒绝", exc.errors()[0]["loc"][0])
        else:
            print(repr(value), strict, "通过", item.page, type(item.page).__name__)
```

### 按执行顺序读

| 行 | 当场发生了什么 | 为什么需要它 |
|---|---|---|
| 1 | `from … import …` 从同一包取出三个名字，分别是模型基类、字段规则和校验异常类。 | 让类型声明、规则与错误处理都能从本文件找到出处。 |
| 2 | `class Query(BaseModel)` 定义一个子类。类名后括号中的对象是基类。 | 继承模型提供的字典加载、校验和字段访问能力。 |
| 3 | `page: int` 注明目标类型，`ge` 表示大于等于，`le` 表示小于等于。 | 这里只给规则，没有给页码默认值。缺少该字段也会失败。 |
| 4 | 外层 `for` 依次取出一个字符串和两个整数。 | 引号让第一个 3 具有文本类型。11 用于单独检验上界。 |
| 5 | 内层循环针对同一个输入依次取假、真两个布尔值。 | 两轮只改校验策略，三种输入共六轮。 |
| 6 | `try` 标记可能出现预期异常的那段操作。 | 失败时让这一轮给出原因，后面的样本仍能检验。 |
| 7 | 字典保存原值，`strict=strict` 左边是参数名，右边是循环变量。类上的 `model_validate` 校验成功才把实例赋给 `item`。 | 在数据进入业务逻辑之前执行类型与范围检查。 |
| 8 | `except … as exc` 只接住校验异常，把本次异常绑定到名字 `exc`。 | 编程错误等其他异常仍能暴露。 |
| 9 | `errors()` 返回错误列表，首个 `[0]` 取第一条，`["loc"]` 取位置元组，最后的 `[0]` 取首段字段名。`repr` 让字符串带上引号。 | 这里仅有一个顶层字段，因此首段位置就足够定位。 |
| 10 | `else` 接在异常处理之后，只有 `try` 正常结束才执行。 | 避免失败时误读上一轮留下的 `item`。 |
| 11 | 通过点号读取页码，再用 `type` 与 `__name__` 显示实际类型名。 | 比较屏幕上同样写作 3 的两种原始值经过校验后变成了什么。 |

### 对照输出

每行先显示原始值，再显示是否严格，随后是结果。

```text
'3' False 通过 3 int
'3' True 拒绝 page
3 False 通过 3 int
3 True 通过 3 int
11 False 拒绝 page
11 True 拒绝 page
```

先横看第一对，再看最后一对。一般模式允许这段数字文本转换成整数。严格模式拒绝此处 Python 字典中的数字文本。11 本来就是整数，却超出了业务允许的范围。类型与范围是两项独立检查。处理 JSON 文本时，有些类型的严格模式行为会有差别，本例结论只针对这里的输入和字段。

**变式思考**　把 `le=10` 改成 `lt=10`，原先的六行能暴露差异吗？

<details>
<summary>展开核对</summary>

六行不会改变。`le` 包含边界，`lt` 要求严格小于，差别只发生在 10。向外层列表加一个整数 10，原约束会让两轮通过，改后的约束会让两轮都拒绝。审查 Agent 的限制条件时，恰好卡在边界的数据往往最有用。

</details>

可对照 [Pydantic 的严格模式说明](https://docs.pydantic.dev/latest/concepts/strict_mode/) 和 [字段约束](https://docs.pydantic.dev/latest/concepts/fields/) 查看参数的适用范围。

## 02 · FastAPI 在什么时候读到了函数参数？

看到 `@app.get`，先确认点号左边的对象是应用还是客户端。在服务端，这一行会把某个路径的 GET 请求与一个处理函数关联起来。OpenAPI 是一种描述接口的格式。让应用生成这份说明，就能在没有启动服务器的情况下检查它把哪些参数放进了路径，哪些参数放进了查询串。

```python
from fastapi import FastAPI
app = FastAPI()
@app.get("/notes/{number}")
def read_note(number: int, brief: bool = False):
    print("进入处理函数")
    return {"number": number, "brief": brief}
spec = app.openapi()
route = spec["paths"]["/notes/{number}"]["get"]
params = route["parameters"]
for field in sorted(params, key=lambda p: p["name"]):
    print(field["name"], field["in"], field.get("required", False), field["schema"]["type"])
```

### 逐行追踪

| 行 | 读法与理由 |
|---|---|
| 1 | 从 `fastapi` 包直接取得 `FastAPI` 类，大小写有区别。 |
| 2 | 类名加圆括号创建应用实例，变量 `app` 接住它。此处还没有运行监听服务。 |
| 3 | `@` 表示装饰器。应用先根据字符串路径准备登记动作，花括号中的 `number` 代表路径中会变化的部分。这个字符串没有 `f` 前缀，花括号由框架解释。 |
| 4 | `def` 创建函数，随后装饰器登记它。`number` 与路径占位名相同，`int` 说明所需类型。`brief` 没出现在路径里，是带默认值的简单布尔参数，框架将其解释成查询参数。 |
| 5 | 这行缩进在函数体里。若真的进入函数，屏幕上才会出现这条记录。 |
| 6 | `return` 构造一个新字典，左边是字符串键，右边是这次调用收到的值。本次只查说明，不会执行此行。 |
| 7 | `app.openapi()` 获取应用的 OpenAPI 描述，返回可按键访问的嵌套字典。 |
| 8 | 三次下标依次选择全部路径、指定路径模板和该路径的 GET 操作。这里的 `"get"` 是字典键。 |
| 9 | `parameters` 键对应这个操作的参数说明列表。 |
| 10 | `sorted` 创建排序后的列表，`lambda p: p["name"]` 让每项按名字排序，`for` 再逐个取出。这样输出次序不依赖框架的排列习惯。 |
| 11 | `print` 依次读参数名、来源、是否必需、内部类型。`field["in"]` 的 `in` 在引号内，是描述数据里的一个键。若省略必需标记，`get` 按默认的 False 处理。 |

### 对照输出

```text
brief query False boolean
number path True integer
```

少了哪一行？没有出现“进入处理函数”。定义、登记、生成说明和响应某条请求分别发生在不同阶段。这份说明能帮你核对参数声明，无法证明一次真实请求会被允许访问，也无法证明函数返回的数据来自正确的数据库。直接在 Python 中调用这个普通函数还会跳过框架的请求解析流程。

**变式思考**　将 `brief: bool = False` 改为 `brief: bool`，它会跑到路径里吗？

<details>
<summary>展开核对</summary>

`brief` 仍来自查询串，第一行的必需标记变为 True。去掉默认值只改变能否省略参数。路径模板仍然只有 `{number}`，所以参数来源没有变化。重新运行脚本可以避免看到上一次生成并缓存的接口描述。

</details>

进一步阅读 [FastAPI 对路径参数的解释](https://fastapi.tiangolo.com/tutorial/path-params/)、[查询参数与默认值](https://fastapi.tiangolo.com/tutorial/query-params/) 和 [OpenAPI 生成机制](https://fastapi.tiangolo.com/how-to/extending-openapi/)。

## 03 · HTTPX 发出了请求，为什么没有连网？

客户端的工作可以拆为三步。先把方法、地址和参数整理成请求对象，再交给负责传送的组件，最后把响应交回业务代码。HTTPX 允许在创建客户端时更换传送组件。下面的 `MockTransport` 把请求交给本地函数，函数返回一份响应。这样既能观察真正的请求对象，也不需要远程服务。

```python
import httpx
def answer(request):
    print(request.method, request.url.path)
    number = request.url.params["number"]
    return httpx.Response(200, json={"received": number})
transport = httpx.MockTransport(answer)
with httpx.Client(transport=transport, trust_env=False) as client:
    response = client.get("https://example.invalid/lookup", params={"number": 3})
    response.raise_for_status()
    value = response.json()["received"]
    print(value, type(value).__name__)
```

### 按真实调用顺序读

| 行 | 读法与理由 |
|---|---|
| 1 | `import httpx` 绑定模块名。后面的类都通过模块上的点号访问。 |
| 2 | `def` 建立回调函数，`request` 是它稍后会收到的请求对象。此时跳过所有缩进行。 |
| 6 | `MockTransport(answer)` 保存回调。`answer` 不加括号代表把函数本身交出去，暂时不执行。 |
| 7 | `transport=transport` 把上一步的实例传给客户端。`trust_env=False` 避免使用环境中的代理等配置。`with … as` 绑定客户端并安排离开代码块时关闭它。 |
| 8 | `get` 在这里是客户端的方法。`params` 字典让 HTTPX 生成查询串，客户端把请求交给指定的传输组件。要等回调返回之后，`response` 才能拿到值。 |
| 3 | 进入回调，`request.method` 给出请求方法，`request.url.path` 只给路径，不含查询串。 |
| 4 | 点号先取得 URL 的查询参数，再用字符串键取出值。URL 中的 `3` 已经变成文本。 |
| 5 | `Response` 的第一个参数指定状态码，`json=` 负责将字典编码成响应正文。`return` 将整份响应交给传输组件。 |
| 9 | 在消费正文前调用 `raise_for_status()` 检查状态。本次为成功的 200，可以继续。 |
| 10 | `response.json()` 把正文解析回来，方括号取出对象内的 `received` 字段。 |
| 11 | `type(value).__name__` 让值与类型一同出现，避免只凭显示内容猜测数字类型。 |

### 对照输出

```text
GET /lookup
3 str
```

这里没有执行真实的域名解析、连接或服务器查询。让请求留在本地的是注入的 `MockTransport`。`trust_env=False` 仅影响是否读取相关环境配置，单靠它无法保证离线。这个测试适合核对调用方的参数和响应处理，真实网络超时和服务端逻辑需要分别验证。

**变式思考**　如果回调把 `200` 换成 `404`，明明响应里仍有 `received`，最后还能输出 `3 str` 吗？

<details>
<summary>展开核对</summary>

不能。回调仍会先打印方法和路径。响应回到第 9 行时，`raise_for_status()` 会抛出 `httpx.HTTPStatusError`，后面的 JSON 读取与打印随之跳过。离开 `with` 时仍会关闭客户端。要给读者展示更友好的说明，可以在调用边界单独处理这种状态异常。

</details>

可以沿 [HTTPX 模拟传输组件](https://www.python-httpx.org/advanced/transports/) 与 [状态检查](https://www.python-httpx.org/quickstart/) 继续阅读。

## 04 · Requests 准备好的请求里究竟有什么？

换一份代码，Agent 用的是 Requests。要查看它最终准备发往哪个地址，完全可以停在发送之前。`Request` 代表请求意图，`PreparedRequest` 是经过编码、合并设置后得到的请求。`Session` 保存多次请求共用的状态。本例给会话加一个示例请求头，观察这个设置何时进入请求。

```python
import requests
draft = requests.Request("GET", "https://example.invalid/notes", params={"q": "A&B"})
with requests.Session() as session:
    session.trust_env = False
    session.headers["X-Reader"] = "book"
    ready = session.prepare_request(draft)
    print(ready.method, ready.path_url)
    print(ready.headers.get("X-Reader", "缺少"))
```

### 逐行追踪

| 行 | 读法与理由 |
|---|---|
| 1 | 导入 `requests` 模块，让 `Request` 类和 `Session` 类的来源保持清晰。 |
| 2 | 两个位置参数分别给出方法和地址，`params=` 是关键字参数，接收查询字典。字符串里的 `&` 属于搜索词。 |
| 3 | `Session()` 创建可复用的会话，`with` 负责退出时清理。变量 `session` 只是一种常用命名。 |
| 4 | 给实例属性赋布尔值 False，降低本次准备过程受外部环境设置影响的可能。 |
| 5 | 先取会话的请求头映射，再给自定义键赋值。这个设置属于会话，草稿没有提供同名头。 |
| 6 | `prepare_request` 合并会话状态并准备请求，将结果交给 `ready`。没有调用 `send`，因此不会发送。 |
| 7 | 读取准备好的请求方法和 `path_url`。后者展示路径及查询串，不包含主机名。 |
| 8 | 此处 `get` 是请求头映射的查询方法。键不存在时取第二个参数作为默认提示。 |

### 对照输出

```text
GET /notes?q=A%26B
book
```

查询值内部的 `&` 被写成 `%26`，从而保留了原来的搜索词。排查请求问题时，可以对比准备前后的关键字段。处理真实资料时只展示确有必要的字段，请求头和查询串都可能带有私人数据。

**变式思考**　将第 6 行的右侧改成 `draft.prepare()`，第二行还会打印 `book` 吗？

<details>
<summary>展开核对</summary>

会打印缺少。请求草稿可以自己编码查询参数，但没有接收另外那个会话上的默认头。最后的 `get` 因而使用了默认文本。读到会话对象时，继续确认实际执行准备动作的是哪一个对象。

</details>

可对照 [Requests 关于已准备请求的说明](https://requests.readthedocs.io/en/latest/user/advanced/) 核对这两种调用的区别。

## 05 · SQLAlchemy 2 的 select 什么时候真正执行？

ORM 是对象关系映射。类及其属性可以说明表和列的结构，数据库查出的记录又可以映射成能用点号读取的对象。读 ORM 代码时，先认清三种角色。引擎负责连接数据库，映射类描述记录，`Session` 协调对象读写与事务。这里的会话与 Requests 的会话重名，用途完全不同。

本例先登记两行笔记，再开启另一段会话查询已提交的记录。数据库使用 SQLite 内存模式，整个脚本在同一个线程中使用同一个引擎。`sqlite://` 在这里指定内存数据库，不会创建磁盘文件。

```python
from sqlalchemy import create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column
class Base(DeclarativeBase):
    pass
class Note(Base):
    __tablename__ = "notes"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column()
engine = create_engine("sqlite://")
Base.metadata.create_all(engine)
with Session(engine) as writer:
    writer.add_all([Note(id=2, title="目录"), Note(id=3, title="函数")])
    writer.commit()
query = select(Note).where(Note.id >= 3).order_by(Note.id)
with Session(engine) as reader:
    notes = reader.scalars(query).all()
    print([(note.id, note.title) for note in notes])
engine.dispose()
```

### 分段跟踪

| 行 | 读法与理由 |
|---|---|
| 1 | 从核心包取得创建引擎和构造查询的函数。 |
| 2 | 从 ORM 子模块导入声明基类、映射类型、会话类和列定义工具。`from … import` 让后面可以直接写这些名字。 |
| 3 | 新类 `Base` 继承 `DeclarativeBase`，给项目中的映射类提供共用的声明基础。 |
| 4 | `pass` 占据类体，表示这里不再添加自己的行为。继承得到的能力仍然存在。 |
| 5 | `Note` 继承项目基类，代表某一类记录。 |
| 6 | 特殊类属性 `__tablename__` 明确这类记录存放的表名。 |
| 7 | `Mapped[int]` 描述映射到整数的属性，`primary_key=True` 让编号成为标识记录的主键。 |
| 8 | `Mapped[str]` 表示字符串列。`mapped_column()` 使用声明信息推断对应的列类型。 |
| 9 | 创建引擎并保存引用。此时只确定连接目标和方式。 |
| 10 | `metadata` 收集表定义，`create_all` 在这个新数据库里建立已声明的表。这一步会访问数据库。 |
| 11 | `with Session(engine)` 创建写入会话，在离开代码块时关闭。 |
| 12 | 两次 `Note(...)` 用关键字参数建立两个实例。列表把它们打包交给 `add_all`，加入本次待写集合。 |
| 13 | `commit()` 会先把需要写入的变化同步给数据库，再提交当前事务。单独关闭会话不会替本例完成这次提交。 |
| 14 | `select` 选中实体，`where` 加入编号条件，`order_by` 明确排序。`Note.id` 在类上参与构造比较表达式，此处尚未取回数据。 |
| 15 | 用同一引擎开另一个会话，避免把刚创建的两个本地变量误当成查询结果。 |
| 16 | `scalars(query)` 发起查询，从每行结果取第一项。本次选中的是整个 `Note` 实体，所以拿到的是对象。`all()` 收集全部命中记录。 |
| 17 | 列表推导式逐个读取实例上的实际编号和标题，再构成二元组。这样打印的是确定的业务字段。 |
| 18 | 在两个会话均已退出后释放引擎连接池资源。这里是一次性实验，长时间运行的服务通常会跨请求复用引擎。 |

### 对照输出

```text
[(3, '函数')]
```

把第 14 行的 `Note.id` 和第 17 行的 `note.id` 圈起来。前一个属于类，帮助构造数据库表达式。后一个属于实例，在这里取得具体整数。差一个字母的大小写，所在阶段就变了。

**变式思考**　如果把条件改成 `Note.id >= 2`，还需要 `order_by` 吗？

<details>
<summary>展开核对</summary>

改动后两行都满足条件，保留排序将得到 `[(2, '目录'), (3, '函数')]`。筛选只决定选中哪些记录。若输出或分页要求按编号递增，仍然需要明确排序。这里编号是主键，没有并列。用可能重复的字段排序时，还要考虑补一个稳定的次级排序键。

</details>

进一步阅读 [SQLAlchemy 2 ORM 快速入门](https://docs.sqlalchemy.org/en/20/orm/quickstart.html) 和 [SQLite 连接设置](https://docs.sqlalchemy.org/en/20/dialects/sqlite.html)。

## 合上代码，检查你在追什么

| 接到的排错问题 | 优先追到哪一行 | 再核对什么 |
|---|---|---|
| 数字文本为什么被接收 | 实验 01 第 7 行 | 严格模式、字段类型和范围约束 |
| 接口声明了却没有输出 | 实验 02 第 3、7 行 | 是否只完成登记与生成说明，是否实际处理过请求 |
| 本地测试为何能拿到 200 | 实验 03 第 6、7 行 | 传输组件的来源，能否代表真实服务 |
| 默认请求头怎么丢了 | 实验 04 第 6 行 | 准备动作属于草稿还是会话 |
| 明明构造了查询却没取到数据 | 实验 05 第 13、14、16 行 | 写入是否提交、查询是否执行、筛选是否排除了目标 |

最后用一句话解释你找到的那一行。试着把动作说清楚，例如“它拿着原始字典，按模型规则校验成功后才得到一个能读取页码的实例”。如果只能说出库名，请回到对应的逐行表，再找一次动作和返回值。


[下载五份源码](../frameworks/README.md)　 /　 [回到目录](../SUMMARY.md)
