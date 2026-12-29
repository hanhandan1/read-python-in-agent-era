**简体中文**　·　[English](README.en.md)

# Python，像看书一样在 Agent 开发中读懂代码

[动手读代码 · 1.1](appendix/studio.md) · [下载 1.1 离线版](https://github.com/hanhandan1/read-python-in-agent-era/archive/refs/tags/v1.1.zip) · [直达 115 个实验](https://hanhandan1.github.io/read-python-in-agent-era/?lang=zh-CN#studio)

> [!TIP]
> **正式版 1.1 → [打开中文阅读器](https://hanhandan1.github.io/read-python-in-agent-era/?lang=zh-CN)**
>
> 无需安装 Python。点击「下一步」观察变量与输出，或切换到「改动版」比较两次运行。右上角可以切换中英文正文和深浅色主题。
>
> [第 19 章 · 试读字典取值](https://hanhandan1.github.io/read-python-in-agent-era/?lang=zh-CN#19)　·　[图解实验 · 变量与内存](https://hanhandan1.github.io/read-python-in-agent-era/?lang=zh-CN#lab1)　·　[下载离线版](https://github.com/hanhandan1/read-python-in-agent-era/archive/refs/tags/v1.1.zip)

[![Python，像看书一样在 Agent 开发中读懂代码](assets/cover.svg)](https://hanhandan1.github.io/read-python-in-agent-era/?lang=zh-CN)

**[从第 1 章开始](book/001%20源码、解释器与%20print%20输出.md)　 ·　 [完整目录](SUMMARY.md)　 ·　 [六条学习路线](ROADMAP.md)　 ·　 [离线阅读器与图解](visualizations/README.md)**

Agent 告诉你“查询已完成”，终端里也恰好有这五个字。你能从代码里找出它查了什么、查了几次、失败时又会说什么吗？

这本书从这样的疑问出发。先学会把一行 Python 翻译成自己的话，再跟着一个值穿过函数、类和文件。最后，拿一个能运行的馆规助手，亲手验证 Agent 交来的修改有没有改变原来的行为。

**正式版 1.1** · [阅读第 127 章起的工程实践](book/127%20%E4%BB%8E%E5%86%85%E5%AD%98%E9%87%8C%E7%9A%84%E5%AD%97%E8%8A%82%E5%88%B0%E7%A3%81%E7%9B%98%E4%B8%8A%E7%9A%84%E6%96%87%E4%BB%B6.md) · [贯穿项目](projects/assistant/README.md) · [库与源码](appendix/toolkit.md)。在线和离线阅读器均支持中英文切换。

## 先试读 10 分钟

1. 打开[第 19 章](book/019%20字典取值与缺失键.md)。用手挡住输出，猜一下“缺少评分”和“评分是空值”分别会得到什么。
2. 找到读字典的那一行。用旁边的知识回顾解释方法、参数、键和后备值。
3. 读第二段无注释代码。先讲出它和原例哪里不同，再展开答案。能说出为什么，才算读完。

刚接触编程，可以先看[第一次打开 .py 文件](appendix/start.md)。已经跟着旧课程读到类与对象，可以从[第 43 章](book/043%20类与实例.md)接上。每篇按知识依赖分组，篇末有一道复盘题。

## 阅读器预览

[![1.1 浅拷贝模拟，两份外层列表共享内层列表](assets/studio-11-zh.png)](https://hanhandan1.github.io/read-python-in-agent-era/?lang=zh-CN#lab4)

试试实验 004。先选浅拷贝，走到第 3 步，观察 A 和 B 如何通过箭头指向内层列表 C。再换深拷贝，比较两次打印结果。

| [逐行回放 · 第 19 章](https://hanhandan1.github.io/read-python-in-agent-era/?lang=zh-CN#19) | [深色模式 · 变量与内存](https://hanhandan1.github.io/read-python-in-agent-era/?lang=zh-CN#lab1) |
|:---:|:---:|
| [![代码运行到 print 之前，score 的值是 None](assets/trace-31-zh.png)](https://hanhandan1.github.io/read-python-in-agent-era/?lang=zh-CN#19) | [![通过 b 追加元素后，a 也能看到变化](assets/lab-31-zh.png)](https://hanhandan1.github.io/read-python-in-agent-era/?lang=zh-CN#lab1) |

## 选择一篇

| 篇 | 从这里进入 | 这篇怎么读 |
|---:|---|---|
|01|[从双击脚本到第一行输出](book/001%20%E6%BA%90%E7%A0%81%E3%80%81%E8%A7%A3%E9%87%8A%E5%99%A8%E4%B8%8E%20print%20%E8%BE%93%E5%87%BA.md)|读程序先找动词。一段文字可以是说明，也可以是传给函数的材料。|
|02|[值、类型与真假](book/008%20%E9%99%A4%E6%B3%95%E3%80%81%E6%95%B4%E9%99%A4%E4%B8%8E%E5%8F%96%E4%BD%99.md)|同一个字符写在引号内外，可能让运算走向不同的结果。|
|03|[容器与共享引用](book/015%20%E7%B4%A2%E5%BC%95%E4%B8%8E%E5%88%87%E7%89%87.md)|先认出容器，再判断代码拿走了一项、复制了外层，还是直接修改原对象。|
|04|[条件、循环与异常](book/022%20%E6%9D%A1%E4%BB%B6%E5%88%86%E6%94%AF.md)|每一条提前结束的路径都值得追踪。先问谁会跳过下一行。|
|05|[从参数追到返回值](book/029%20%E5%87%BD%E6%95%B0%E5%AE%9A%E4%B9%89%E4%B8%8E%E8%B0%83%E7%94%A8.md)|把函数当作一份约定。找出它带走的材料、交回的值，以及顺手改动的外部状态。|
|06|[把紧凑写法摊开读](book/036%20%E5%88%97%E8%A1%A8%E6%8E%A8%E5%AF%BC%E5%BC%8F.md)|一行代码也有执行次序。先圈出数据来源，再找筛选条件和最终表达式。|
|07|[对象怎样分工](book/043%20%E7%B1%BB%E4%B8%8E%E5%AE%9E%E4%BE%8B.md)|一个点号背后有两层问题。谁拥有这份状态，谁负责实现这个动作？|
|08|[迭代、包装与资源管理](book/050%20%E8%BF%AD%E4%BB%A3%E5%99%A8%E4%B8%8E%20next.md)|有些代码先描述待办动作，等另一行来触发。|
|09|[类型提示与数据边界](book/057%20%E7%B1%BB%E5%9E%8B%E6%8F%90%E7%A4%BA.md)|标注描述作者的预期。遇到外部数据，还要继续寻找真正执行验证的语句。|
|10|[模块、入口与配置](book/064%20%E5%AF%BC%E5%85%A5%E4%B8%8E%E5%88%AB%E5%90%8D.md)|跨文件阅读时，把导入阶段和业务调用阶段分开画。|
|11|[文件、文本与标准库](book/071%20pathlib%20%E8%B7%AF%E5%BE%84%E8%A7%A3%E6%9E%90.md)|追一条记录从路径到字节，再到 Python 对象的旅程。|
|12|[网络请求与数据库](book/078%20URL%20%E6%9F%A5%E8%AF%A2%E5%8F%82%E6%95%B0%E7%BC%96%E7%A0%81.md)|每跨过一个边界，都重新检查数据的格式和含义。|
|13|[并发、异步与时间](book/085%20%E4%B8%B2%E8%A1%8C%E4%B8%8E%E5%B9%B6%E5%8F%91.md)|先画两条时间线，找出真正可以重叠的等待，再判断共享数据由谁写入。|
|14|[模型能看到什么](book/092%20%E5%88%86%E8%AF%8D%E4%B8%8E%20Token%20%E7%BC%96%E5%8F%B7.md)|从请求里实际包含的内容推断模型知道什么。区分输入、可用上下文和模型的猜测。|
|15|[工具调用与 Agent 循环](book/099%20Agent%20%E5%86%B3%E7%AD%96%E5%BE%AA%E7%8E%AF.md)|把模型建议和程序动作分开跟踪。只有宿主执行的那一步会产生实际副作用。|
|16|[检索、记忆与工作流](book/106%20RAG%20%E6%96%87%E6%9C%AC%E5%88%86%E5%9D%97.md)|看一份回答能不能沿着引用退回原始材料。|
|17|[读改动、找错误、做验证](book/113%20%E8%B0%83%E7%94%A8%E9%93%BE%E4%B8%8E%E6%95%B0%E6%8D%AE%E6%BA%90.md)|把一句模糊的需求改写成能被一个小例子推翻的承诺。|
|18|[从小片段到完整交付](book/120%20%E9%A6%86%E8%A7%84%E5%8A%A9%E6%89%8B%E9%9C%80%E6%B1%82%E4%B8%8E%E9%AA%8C%E6%94%B6.md)|拿到一个仓库，先沿成功路径走一遍，再追问失败会留在哪里。|
|19|[脚本怎样在系统里运行](book/127%20%E4%BB%8E%E5%86%85%E5%AD%98%E9%87%8C%E7%9A%84%E5%AD%97%E8%8A%82%E5%88%B0%E7%A3%81%E7%9B%98%E4%B8%8A%E7%9A%84%E6%96%87%E4%BB%B6.md)|从磁盘读到内存，再把问题交给另一个进程。|
|20|[从数据结构到可替换组件](book/131%20%E9%98%9F%E5%88%97%E4%B8%8E%E6%9C%80%E7%9F%AD%E4%BE%9D%E8%B5%96%E8%B7%AF%E5%BE%84.md)|追踪一个工具如何被找到、加载并调用。|
|21|[让数据跨过接口](book/136%20%E6%B5%81%E5%BC%8F%20API%20%E4%B8%8E%E6%B6%88%E6%81%AF%E8%BE%B9%E7%95%8C.md)|分别确认消息和写入操作的结束条件。|
|22|[从向量到 Agent 决策](book/138%20%E5%90%91%E9%87%8F%E5%BD%A2%E7%8A%B6%E4%B8%8E%E5%B5%8C%E5%85%A5%E6%9F%A5%E8%A1%A8.md)|把模型得分、外部响应和宿主动作分开观察。|
|23|[接入记忆与协作者](book/143%20%E9%95%BF%E6%9C%9F%E8%AE%B0%E5%BF%86%E7%9A%84%E9%9A%94%E7%A6%BB%E4%B8%8E%E8%BF%87%E6%9C%9F.md)|每次交接都要保留可核对的来源、编号或版本。|
|24|[让自动化受控且可恢复](book/149%20%E6%B5%8F%E8%A7%88%E5%99%A8%E6%93%8D%E4%BD%9C%E4%B8%8E%E6%96%87%E4%BB%B6%E9%A2%84%E6%BC%94.md)|把可执行动作缩小到读者能独立核对的范围。|
|25|[从界面到可验收的编程助手](book/154%20%E5%89%8D%E7%AB%AF%E4%B8%8E%E6%A1%8C%E9%9D%A2%E4%BA%8B%E4%BB%B6%E7%9A%84%E5%85%88%E5%90%8E%E9%A1%BA%E5%BA%8F.md)|沿着一份候选改动，找到每个可以拒绝它的检查点。|

## 在本机阅读

[下载仓库](https://github.com/hanhandan1/read-python-in-agent-era/archive/refs/tags/v1.1.zip)并解压，双击 [visualizations/index.html](visualizations/index.html)。用目录搜索、单步前进、回看变量，在原例和改动版之间切换。阅读器不连接模型，不执行外部代码。手机或电脑直接看 Markdown 也可以，图解有[静态版](visualizations/README.md)。

需要自己运行时，建议使用 CPython 3.13。在仓库根目录打开终端，按需执行一行。

```powershell
python examples/019.py
python exercises/019.py
python projects/library/main.py "周日还书"
python tests/check.py
```

前两条分别运行原例和练习，第三条从三个文件中追踪一个问题，最后一条核对全书标准库示例。测试会运行仓库代码，先确认来源和修改内容。

## 阅读之外

[知识点速查](cheatsheets/README.md) · [无注释练习](exercises/README.md) · [答案](solutions/README.md) · [深入原理](appendix/deeper.md) · [五个框架](appendix/frameworks.md) · [六个项目](projects/README.md) · [审查清单](appendix/review.md) · [参考资料](appendix/sources.md)

正文为 25 篇 158 章，附 115 个交互实验，每章两份可运行代码。模型、网络和权限相关案例采用本地数据、规则或模拟响应，重点观察控制流、数据变化及证据。模拟结果不能用于判断真实模型质量。框架篇另有独立依赖，详见[环境说明](frameworks/README.md)。

[如何参与校订](CONTRIBUTING.md) · [修订记录](CHANGELOG.md)
