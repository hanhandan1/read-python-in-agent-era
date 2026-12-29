**简体中文**　·　[English](README.en.md)

# Python，像看书一样在 Agent 开发中读懂代码

> [!TIP]
> **建议使用在线阅读网站 → [打开中文阅读器](https://hanhandan1.github.io/read-python-in-agent-era/?lang=zh-CN)**
>
> 无需安装 Python。点击「下一步」观察变量与输出，或切换到「改动版」比较两次运行。右上角可以切换中英文界面和深浅色主题。
>
> [第 19 章 · 试读字典取值](https://hanhandan1.github.io/read-python-in-agent-era/?lang=zh-CN#19)　·　[图解实验 · 变量与内存](https://hanhandan1.github.io/read-python-in-agent-era/?lang=zh-CN#lab1)　·　[下载离线版](https://github.com/hanhandan1/read-python-in-agent-era/archive/refs/heads/main.zip)

[![Python，像看书一样在 Agent 开发中读懂代码](assets/cover.svg)](https://hanhandan1.github.io/read-python-in-agent-era/?lang=zh-CN)

**[从第 1 章开始](book/001%20源码、解释器与%20print%20输出.md)　 ·　 [完整目录](SUMMARY.md)　 ·　 [五条学习路线](ROADMAP.md)　 ·　 [离线阅读器与图解](visualizations/README.md)**

Agent 告诉你“查询已完成”，终端里也恰好有这五个字。你能从代码里找出它查了什么、查了几次、失败时又会说什么吗？

这本书从这样的疑问出发。先学会把一行 Python 翻译成自己的话，再跟着一个值穿过函数、类和文件。最后，拿一个能运行的馆规助手，亲手验证 Agent 交来的修改有没有改变原来的行为。

## 先试读 10 分钟

1. 打开[第 19 章](book/019%20字典取值与缺失键.md)。用手挡住输出，猜一下“缺少评分”和“评分是空值”分别会得到什么。
2. 找到读字典的那一行。用旁边的知识回顾解释方法、参数、键和后备值。
3. 读第二段无注释代码。先讲出它和原例哪里不同，再展开答案。能说出为什么，才算读完。

刚接触编程，可以先看[第一次打开 .py 文件](appendix/start.md)。已经跟着旧课程读到类与对象，可以从[第 43 章](book/043%20类与实例.md)接上。每篇 7 章，篇末有一道复盘题。

## 阅读器预览

| [逐行回放 · 第 19 章](https://hanhandan1.github.io/read-python-in-agent-era/?lang=zh-CN#19) | [深色模式 · 变量与内存](https://hanhandan1.github.io/read-python-in-agent-era/?lang=zh-CN#lab1) |
|:---:|:---:|
| [![代码运行到 print 之前，score 的值是 None](assets/trace-zh.png)](https://hanhandan1.github.io/read-python-in-agent-era/?lang=zh-CN#19) | [![通过 b 追加元素后，a 也能看到变化](assets/lab-zh.png)](https://hanhandan1.github.io/read-python-in-agent-era/?lang=zh-CN#lab1) |

## 选择一篇

| 篇 | 从这里进入 | 这篇怎么读 |
|---:|---|---|
|01|[从双击脚本到第一行输出](book/001%20源码、解释器与%20print%20输出.md)|读程序先找动词。一段文字可以是说明，也可以是传给函数的材料。|
|02|[值、类型与真假](book/008%20除法、整除与取余.md)|同一个字符写在引号内外，可能让运算走向不同的结果。|
|03|[容器与共享引用](book/015%20索引与切片.md)|先认出容器，再判断代码拿走了一项、复制了外层，还是直接修改原对象。|
|04|[条件、循环与异常](book/022%20条件分支.md)|每一条提前结束的路径都值得追踪。先问谁会跳过下一行。|
|05|[从参数追到返回值](book/029%20函数定义与调用.md)|把函数当作一份约定。找出它带走的材料、交回的值，以及顺手改动的外部状态。|
|06|[把紧凑写法摊开读](book/036%20列表推导式.md)|一行代码也有执行次序。先圈出数据来源，再找筛选条件和最终表达式。|
|07|[对象怎样分工](book/043%20类与实例.md)|一个点号背后有两层问题。谁拥有这份状态，谁负责实现这个动作？|
|08|[迭代、包装与资源管理](book/050%20迭代器与%20next.md)|有些代码先描述待办动作，等另一行来触发。|
|09|[类型提示与数据边界](book/057%20类型提示.md)|标注描述作者的预期。遇到外部数据，还要继续寻找真正执行验证的语句。|
|10|[模块、入口与配置](book/064%20导入与别名.md)|跨文件阅读时，把导入阶段和业务调用阶段分开画。|
|11|[文件、文本与标准库](book/071%20pathlib%20路径解析.md)|追一条记录从路径到字节，再到 Python 对象的旅程。|
|12|[网络请求与数据库](book/078%20URL%20查询参数编码.md)|每跨过一个边界，都重新检查数据的格式和含义。|
|13|[并发、异步与时间](book/085%20串行与并发.md)|先画两条时间线，找出真正可以重叠的等待，再判断共享数据由谁写入。|
|14|[模型能看到什么](book/092%20分词与%20Token%20编号.md)|从请求里实际包含的内容推断模型知道什么。区分输入、可用上下文和模型的猜测。|
|15|[工具调用与 Agent 循环](book/099%20Agent%20决策循环.md)|把模型建议和程序动作分开跟踪。只有宿主执行的那一步会产生实际副作用。|
|16|[检索、记忆与工作流](book/106%20RAG%20文本分块.md)|看一份回答能不能沿着引用退回原始材料。|
|17|[读改动、找错误、做验证](book/113%20调用链与数据源.md)|把一句模糊的需求改写成能被一个小例子推翻的承诺。|
|18|[从小片段到完整交付](book/120%20馆规助手需求与验收.md)|拿到一个仓库，先沿成功路径走一遍，再追问失败会留在哪里。|

## 在本机阅读

[下载仓库](https://github.com/hanhandan1/read-python-in-agent-era/archive/refs/heads/main.zip)并解压，双击 [visualizations/index.html](visualizations/index.html)。用目录搜索、单步前进、回看变量，在原例和改动版之间切换。阅读器不连接模型，不执行外部代码。手机或电脑直接看 Markdown 也可以，图解有[静态版](visualizations/README.md)。

需要自己运行时，建议使用 CPython 3.13。在仓库根目录打开终端，按需执行一行。

```powershell
python examples/019.py
python exercises/019.py
python projects/library/main.py "周日还书"
python tests/check.py
```

前两条分别运行原例和练习，第三条从三个文件中追踪一个问题，最后一条核对全书标准库示例。测试会运行仓库代码，先确认来源和修改内容。

## 阅读之外

[知识点速查](cheatsheets/README.md) · [无注释练习](exercises/README.md) · [答案](solutions/README.md) · [深入原理](appendix/deeper.md) · [五个框架](appendix/frameworks.md) · [五个项目](projects/README.md) · [审查清单](appendix/review.md) · [参考资料](appendix/sources.md)

正文为 126 章，每章两份可运行代码。模型、网络和权限相关案例采用本地数据、规则或模拟响应，重点观察控制流、数据变化及证据。模拟结果不能用于判断真实模型质量。框架篇另有独立依赖，详见[环境说明](frameworks/README.md)。

[如何参与校订](CONTRIBUTING.md) · [修订记录](CHANGELOG.md)
