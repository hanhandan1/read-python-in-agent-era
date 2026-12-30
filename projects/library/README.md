[English](../../en/projects/library/README.md) · [全书目录](../../SUMMARY.md)

# 馆规助手 · 让每一句答复都能查回原文

从第 126 章的关键词提取转到这里的完整主题匹配。沿 main、answer、propose 追踪“夜间还书”，确认程序在调用 search 前就已停止。

[全书目录](../../SUMMARY.md) · [程序入口](main.py) · [决策与检查](agent.py) · [资料与检索](tools.py) · [自动化测试](test_agent.py)

第 126 章留下一道题。读者问“夜间还书”，只认关键词的程序可能忽略“夜间”。本项目把提问范围缩到几种能验证的完整问法。它能分别解释自己查到了什么、没有查到什么，以及哪些问题需要先澄清。

我们把一条调用链拆成四个文件。资料全是虚构的，检索只访问内存。一个固定策略模拟模型提出工具调用的动作，应用核对意图和参数，再决定是否执行。全程不需要网络、账号、API 密钥或第三方包。

## 先跑一次，再沿着输出往回找

在本目录打开终端，使用 Python 3.13。Windows 上如果命令名是 py，可以把下面每条命令开头的 python 换成 py -3.13。每次只运行一行。

```powershell
python main.py "周日还书"
python main.py "夜间还书"
python main.py "值班表"
python main.py "周末补卡"
python main.py "补卡" --budget 0
python -m unittest -v
```

| 命令行 | 从哪里读起 | 预期观察 |
| --- | --- | --- |
| 1 | python 启动解释器，main.py 是入口，双引号把提问作为一个位置参数传递。 | 【R1】周末可自助还书 |
| 2 | 同一个脚本换了问题，未支持的时间限制会在决策阶段触发澄清。 | 请按支持的主题提问 |
| 3 | 值班表是支持的主题，但工具先判断可见范围。 | 暂无资料 |
| 4 | 搜索要求同一条公开资料同时提及周末和补卡。 | 暂无资料 |
| 5 | --budget 传递可选参数。零次额度使程序在决策之前就返回。 | 没有查询额度 |
| 6 | -m 按模块名启动标准库的 unittest。-v 列出每个测试方法的结果。 | 五组测试全部通过时末尾显示 OK |

## 一条查询的往返路径

```mermaid
flowchart TD
    entry["main.py 接收问题"] --> budget{"至少能查一次吗"}
    budget -->|否| stop["没有查询额度"]
    budget -->|是| decide["agent.py 生成建议"]
    decide --> check{"动作、主题、原问题一致吗"}
    check -->|否| decline["澄清或拒绝"]
    check -->|是| search["tools.py 先筛范围再匹配"]
    search --> count{"命中几条"}
    count -->|零条| empty["暂无资料"]
    count -->|多条| review["人工复核"]
    count -->|一条| quote["按编号引用原句"]
```

先用“周日还书”走一遍。请用手沿着每一行数据看它如何换了形状。

| 所在位置 | 这一步拿到的值 | 为什么要变化 |
| --- | --- | --- |
| main 接收 | 周日还书 | 保留读者原话，以后用它复查建议 |
| normalize 规范化 | 周末还书 | 将已约定的别名换成词表中的名称 |
| propose 决策 | 工具名 search，主题周末还书 | 明确准备做的动作，此时还没有接触资料 |
| answer 检查 | 两个检索词周末、还书 | 在可信代码里确定检索条件，模型不能传入任意权限 |
| search 过滤 | 公开记录 R1、R3 | 每条记录先检查范围，内部记录在检查内容前跳过 |
| search 返回 | R1 及其原文 | R3 没有同时满足两个词 |
| answer 返回 | 【R1】周末可自助还书 | 让读者知道这条话从哪里来 |

预算是每次提问最多允许的工具调用次数。当前代码只有一个调用点，没有重试循环，给五次也只会用一次。测试通过记录调用次数来验证这个约束。扩展到多轮时需要在每次工具执行前检查和扣减同一份剩余额度。

## 逐行读源码

每个表格都对照旁边的源文件，行号包含空行。打开两份文件时，先在这里定位行号，再切到源码查看上下两行的缩进。测试文件放在最后，方便回头检查每条分支。

### [main.py](main.py) · 程序入口与参数

| 行 | 源码 | 这一行为什么在这里 |
| --- | --- | --- |
| 1 | <code>from argparse import ArgumentParser</code> | 从标准库导入负责读取命令行参数的类。 |
| 2 | <code>from agent import answer</code> | 在同目录的 agent.py 里找 answer 函数，导入时只取得函数本身。 |
| 5 | <code>def main():</code> | def 定义命令行入口，空括号表示调用它不需要额外传参。 |
| 6 | <code>parser = ArgumentParser(description="查询公开馆规")</code> | 调用类，生成参数解析器，关键字实参指定帮助文字。 |
| 7 | <code>parser.add_argument("question", nargs="?", default="周日还书")</code> | 点号选择方法。问号表示位置参数可以省略，省略时用默认问题。 |
| 8 | <code>parser.add_argument("--budget", type=int, default=1)</code> | 双连字符命名可选项。把 int 函数交给解析器，用它转换用户输入的数字。 |
| 9 | <code>args = parser.parse_args()</code> | 读取命令行并校验格式。类型转换失败时解析器会向用户报告错误。 |
| 10 | <code>print(answer(args.question, args.budget))</code> | 从属性取出问题和预算。先调用内层函数得到答复，再调用外层 print 展示。 |
| 13 | <code>if __name__ == "__main__":</code> | 双等号比较当前模块名。直接运行入口脚本时条件成立，作为库导入时跳过。 |
| 14 | <code>main()</code> | 括号触发上面定义的入口函数，缩进表示只有条件成立才运行。 |

### [agent.py](agent.py) · 建议、授权范围与原问题

| 行 | 源码 | 这一行为什么在这里 |
| --- | --- | --- |
| 1 | <code>from tools import search</code> | 按名字导入唯一获准的查询函数，动作范围由应用确定。 |
| 4 | <code>TOPICS = {</code> | 大写名字按惯例标记配置常量。左花括号开始一个字典，键是支持的问法。 |
| 5 | <code>"周末还书": ("周末", "还书"),</code> | 冒号右边的二元组表示同一条记录要同时包含两个词。 |
| 6 | <code>"还书": ("还书",),</code> | 末尾的逗号表示单元素元组，删去逗号会变成一个字符串。 |
| 7 | <code>"补卡": ("补卡",),</code> | 把补卡话题映射到单个查询词。逗号还用于分隔各个键值对。 |
| 8 | <code>"值班表": ("值班表",),</code> | 知道这个问题的问法，不代表获准查看对应记录。 |
| 9 | <code>"周末补卡": ("周末", "补卡"),</code> | 保留周末这个时间限制，不能只按补卡匹配。 |
| 10 | <code>}</code> | 字典到这里结束。定义它没有发出请求。 |
| 13 | <code>def normalize(question):</code> | 把同一条规范化规则集中在一个函数里，供建议和复查两处调用。 |
| 14 | <code>return question.strip().replace("周日", "周末")</code> | 链式调用先去两端空白，再把已知别名换成目录用词。 |
| 17 | <code>def propose(question):</code> | 固定策略扮演提出工具请求的模型。约定参数为读者输入的字符串。 |
| 18 | <code>text = normalize(question)</code> | 调用规范化函数，对照完整问题查找可用的工具参数。 |
| 19 | <code>if text not in TOPICS:</code> | 对字典做成员检查时匹配的是键。完整问法必须在支持列表中。 |
| 20 | <code>return None</code> | 无法识别就提前返回空值，保留用户输入里的未知限制。 |
| 21 | <code>return {"name": "search", "topic": text}</code> | 生成一份请求字典，name 是动作，topic 是参数。此时没有查馆规。 |
| 24 | <code>def answer(question, budget=1, decide=propose):</code> | 默认允许一次工具调用。decide 接收函数对象，测试可以传入另一种建议。 |
| 25 | <code>if type(budget) is not int or budget &lt; 1:</code> | 严格要求正整数。or 左侧为真时不会再求右侧，布尔值也会被拒绝。 |
| 26 | <code>return "没有查询额度"</code> | 额度不足时，连决策函数也不调用。 |
| 27 | <code>request = decide(question)</code> | 用参数传进来的函数模拟决策，得到一份建议或空值。 |
| 28 | <code>if request is None:</code> | is 用于判断对象身份，None 在这里表示问题超出能力。 |
| 29 | <code>return "请按支持的主题提问"</code> | 提醒澄清，避免丢掉夜间等未识别的限定词。 |
| 30 | <code>if type(request) is not dict or set(request) != {"name", "topic"}:</code> | 先验证容器，再把键转为集合。集合相等不看顺序，多键少键都不行。 |
| 31 | <code>return "拒绝请求"</code> | 拒绝携带范围等额外参数的建议。 |
| 32 | <code>topic = request["topic"]</code> | 通过上一步检查后才能安全地按键读取参数。 |
| 33 | <code>if request["name"] != "search" or type(topic) is not str or topic not in TOPICS:</code> | 名称、类型和题目都要满足要求，任一条件不合格就停止。 |
| 34 | <code>return "拒绝请求"</code> | 未登记动作不会运行，也不会尝试把字符串解释成程序。 |
| 35 | <code>if topic != normalize(question):</code> | 重新对照调用方原问题，不能由建议偷偷换成别的已知主题。 |
| 36 | <code>return "请求偏离原问题"</code> | 区分更换主题与未知主题，排查时容易分清原因。 |
| 37 | <code>hits = search(TOPICS[topic])</code> | 这里是唯一的工具执行点。先查受控词表，再把元组交给检索工具。 |
| 38 | <code>if not hits:</code> | 空列表在条件判断里为假，not 让零条结果进入这一分支。 |
| 39 | <code>return "暂无资料"</code> | 统一处理无匹配和无可见材料，避免披露内部条目。 |
| 40 | <code>if len(hits) &gt; 1:</code> | len 统计命中数量，超过一条时无法仅按编号决定有效版本。 |
| 41 | <code>return "请核对版本"</code> | 不自动采用第一条通知，留给人工核对。 |
| 42 | <code>key, text = hits[0]</code> | 取出唯一的二元组，按位置解包成编号和原文。 |
| 43 | <code>return f"【{key}】{text}"</code> | f 字符串把编号与正文插入相应位置，交还入口。 |

### [tools.py](tools.py) · 只读查询与来源

| 行 | 源码 | 这一行为什么在这里 |
| --- | --- | --- |
| 1 | <code>ROWS = (</code> | 用元组存放固定的虚构资料。每行按编号、可见范围、正文的顺序排列。 |
| 2 | <code>("R1", "公开", "周末可自助还书"),</code> | 公开馆规包含时间和动作两个词，供正常命中测试。 |
| 3 | <code>("R2", "内部", "值班表"),</code> | 这条记录只用来验证筛选逻辑，示例源码没有任何真正的秘密。 |
| 4 | <code>("R3", "公开", "补卡请到前台"),</code> | 另一条公开资料没有提及周末，不能证明周末可以补卡。 |
| 5 | <code>)</code> | 右括号结束外层元组。 |
| 8 | <code>def search(terms):</code> | 定义只读工具。受信调用方负责把合法主题换成已知的关键词元组。 |
| 9 | <code>if not terms:</code> | 空词表不应匹配任何内容。空序列传给 all 会得到真，因此要提前处理。 |
| 10 | <code>return []</code> | 用空列表表示没有候选，保持和成功分支相同的返回类型。 |
| 11 | <code>hits = []</code> | 为每次查询创建一份独立列表，避免把上一次结果留给下一个人。 |
| 12 | <code>for key, scope, text in ROWS:</code> | for 依次读元组，三个变量同时接住同一行的三个字段。 |
| 13 | <code>if scope != "公开":</code> | 在检查关键词之前判断范围，新增的未知范围也不会自动获准。 |
| 14 | <code>continue</code> | 跳过当前记录，直接回到循环下一轮。 |
| 15 | <code>if all(term in text for term in terms):</code> | 生成器依次做子串检查，all 遇到第一个不匹配项就停止。 |
| 16 | <code>hits.append((key, text))</code> | append 向列表追加一项，内层括号保证来源和原句始终成对。 |
| 17 | <code>return hits</code> | 缩进退回一层，表示遍历结束后再一次性交出所有候选。 |

### [test_agent.py](test_agent.py) · 回归测试与临时替换

| 行 | 源码 | 这一行为什么在这里 |
| --- | --- | --- |
| 1 | <code>import unittest</code> | 导入标准库测试框架，统一运行测试和报告失败。 |
| 2 | <code>from unittest.mock import patch</code> | 引入测试用的临时替换工具，离开 with 块后会恢复原对象。 |
| 3 | <code>from agent import answer</code> | 导入被测入口，跳过命令行解析层。 |
| 4 | <code>from tools import search</code> | 单独检查检索工具，便于区分哪个文件出了问题。 |
| 7 | <code>class LibraryTests(unittest.TestCase):</code> | 继承测试基类，框架会寻找名字以 test 开头的方法。 |
| 8 | <code>def test_examples(self):</code> | self 是当前测试对象，断言方法由基类提供。 |
| 9 | <code>self.assertEqual(answer(" 周日还书 "), "【R1】周末可自助还书")</code> | 相等断言同时核对去空白、别名、编号和原文。 |
| 10 | <code>self.assertEqual(answer("补卡"), "【R3】补卡请到前台")</code> | 防止程序对每个问题都给同一个答复。 |
| 11 | <code>self.assertEqual(answer("周末补卡"), "暂无资料")</code> | 不允许跨两条资料拼接出不存在的承诺。 |
| 12 | <code>self.assertEqual(answer("夜间还书"), "请按支持的主题提问")</code> | 未知限定条件需要澄清，不能自动抛弃。 |
| 14 | <code>def test_visibility(self):</code> | 这组测试独立核对公开范围和空查询。 |
| 15 | <code>self.assertEqual(search(("值班表",)), [])</code> | 双层括号分别表示调用和单元素元组。工具层不能泄露内部资料。 |
| 16 | <code>self.assertEqual(answer("值班表"), "暂无资料")</code> | 从用户入口再验一次，保证回复没有披露内部条目。 |
| 17 | <code>self.assertEqual(search(()), [])</code> | 空元组传入工具时应得到空列表。 |
| 19 | <code>def test_limits(self):</code> | 从实际调用次数验证预算约束，避免仅凭最终文案下结论。 |
| 20 | <code>with patch("agent.search", wraps=search) as tool:</code> | 在使用函数的模块中替换名字，包装器记录调用并照常转交。 |
| 21 | <code>self.assertEqual(answer("还书", 0), "没有查询额度")</code> | 第二个位置实参改为零，检查预算不足的路径。 |
| 22 | <code>tool.assert_not_called()</code> | 核查前一次请求根本没有触发检索。 |
| 23 | <code>answer("还书", 5)</code> | 给五次额度，当前业务流程仍只需查一次。 |
| 24 | <code>tool.assert_called_once_with(("还书",))</code> | 同时检查调用次数和实际收到的参数。 |
| 26 | <code>def test_requests(self):</code> | 用固定返回值模拟模型提出不符合要求的建议。 |
| 27 | <code>def bad(q):</code> | 局部函数只在当前测试内使用，便于隔离模拟行为。 |
| 28 | <code>return {"name": "edit", "topic": q}</code> | 返回一个保持主题不变却提议了未知动作的请求。 |
| 29 | <code>self.assertEqual(answer("还书", decide=bad), "拒绝请求")</code> | 用关键字参数替换策略，验证未知动作无法执行。 |
| 30 | <code>def extra(q):</code> | 另一个局部函数接收同样的参数，返回不同结构。 |
| 31 | <code>return {"name": "search", "topic": q, "scope": "内部"}</code> | 模拟擅自要求更高访问范围的额外字段。 |
| 32 | <code>self.assertEqual(answer("还书", decide=extra), "拒绝请求")</code> | 即使名称合法，多出字段也会拒绝。 |
| 33 | <code>def wrong(q):</code> | 测试替身刻意忽略传入的问题。 |
| 34 | <code>return {"name": "search", "topic": "补卡"}</code> | 模拟合法动作提出错误的查询主题。 |
| 35 | <code>self.assertEqual(answer("还书", decide=wrong), "请求偏离原问题")</code> | 比较原始问题，检查建议能否改变意图。 |
| 37 | <code>def test_conflict(self):</code> | 在不改真实样本的情况下构造一组冲突公告。 |
| 38 | <code>rows = (("R1", "公开", "周末还书"), ("R4", "公开", "周末暂停还书"))</code> | 两条公告都含同一组关键词。 |
| 39 | <code>with patch("tools.ROWS", rows):</code> | 临时用冲突版本替换工具模块看到的原始元组。 |
| 40 | <code>self.assertEqual(answer("周末还书"), "请核对版本")</code> | 多结果必须转交人工复核。 |
| 43 | <code>if __name__ == "__main__":</code> | 允许直接运行本文件，也允许通过 unittest 自动发现。 |
| 44 | <code>unittest.main()</code> | 启动测试入口，执行断言，失败时返回非零退出状态。 |


## 改一改之后，能说清损失了什么吗

### 练习一　让“星期天还书”也能查到原文

现有程序会要求澄清。请先写下一条新验收用例，再定位一处可以同时改变提出建议和复核建议的地方。

<details>
<summary>展开修改方案及知识回顾</summary>

在 [test_agent.py](test_agent.py) 的 test_examples 方法内，按其他断言的缩进增加一行。

```python
        self.assertEqual(answer("星期天还书"), "【R1】周末可自助还书")
```

self 指当前测试对象，点号选择它的断言方法。内层 answer 接受字符串实参，先返回实际答复。逗号隔开的第二个字符串是预期值。两者不相等，测试就失败。先运行测试，确认它确实能抓到当前缺口。

在 [agent.py](agent.py) 的 normalize 函数中，用下面这行替换原来的 return。

```python
    return question.strip().replace("周日", "周末").replace("星期天", "周末")
```

question 是入口传来的原问题，strip 去两端空白。两次 replace 都先写要找到的旧词，再写替换用的新词。每次调用都会交出一个字符串供下一步使用，return 将规范化结果交回调用方。提出建议和复查原题都使用它，改一处即可。重新运行测试，旧用例和新断言都应通过。

</details>

### 练习二　只把 all 改成 any 会怎样

在 [tools.py](tools.py) 临时改动命中条件，先预测“周末补卡”的结果，再运行测试。验证后把这一行恢复。

<details>
<summary>展开推理及验收标准</summary>

```python
        if any(term in text for term in terms):
```

for 逐个取出查询词，in 检查当前词是否属于原文的子串，生成器按需给出布尔值。any 在第一个真值就停，原来的 all 要求所有词都匹配。if 决定是否进入冒号后方的缩进块。

现在 R1 仅凭周末就入选，R3 仅凭补卡也入选。两条命中会触发“请核对版本”。尽管它比直接承诺可以补卡谨慎，仍然错误地把两份不相关的资料当成版本冲突。test_examples 应当失败。恢复 all 后再次运行，原来的“暂无资料”应重新通过。

</details>

## 交接给真实项目之前

- [agent.py](agent.py) 的 decide 是测试接缝。只能传入应用信任的函数。真实模型返回的数据要先解析和校验，不能把外部提供的代码当作函数执行。
- 这里的范围标签用于理解过滤顺序。所有假资料都写在源码里，任何读者都看得到。真实内部数据应在受控的数据服务里按已验证身份查询。
- 只支持词表列出的完整问法。用户输入“能在周日还书吗”也会触发澄清，这是为保留限定条件接受的取舍。可以用已核实的表达逐条扩充验收表。
- 唯一命中不保证证据仍然有效。真实资料应附带适用分馆、有效期和可核对的来源，遇到冲突时请资料负责人确认。
