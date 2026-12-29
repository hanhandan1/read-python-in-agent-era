[English](../en/appendix/studio.md) · [全书目录](../SUMMARY.md)

# 动手读代码 · 1.1

[打开本地阅读器](../visualizations/index.html)

依次进入「实验室」和「学习路线」。点击符号查释义，点击行号设断点，方向键单步。切换原例和改动版后，先预测再查看结果。打开「我的学习」可以导出笔记、错题和掌握度。导入只合并学习数据，保留已有笔记。

115 个实验对应 115 章的 Python 主线程实录，其中 29 个另有可调原理模拟。原来的 16 个图解保留在对应实验下。编辑区仅模拟基础语法，完整版需保存为 .py 在本机运行。模型、服务与审批均使用本地样本。浏览器可能隔离不同文件路径的存储，请在移动阅读器前导出。

## 先做四个实验

**038** · [019 读懂字典里的缺失字段](../book/019%20%E5%AD%97%E5%85%B8%E5%8F%96%E5%80%BC%E4%B8%8E%E7%BC%BA%E5%A4%B1%E9%94%AE.md)　缺少评分与评分为空如何区分？

**005** · [045 是谁把两个会话的历史混在了一起？](../book/045%20%E7%B1%BB%E5%B1%9E%E6%80%A7%E4%B8%8E%E5%AE%9E%E4%BE%8B%E5%B1%9E%E6%80%A7.md)　会话共享的是哪一份历史？

**014** · [136 流式 API 与消息边界](../book/136%20%E6%B5%81%E5%BC%8F%20API%20%E4%B8%8E%E6%B6%88%E6%81%AF%E8%BE%B9%E7%95%8C.md)　分片末尾的半条消息留在哪里？

**016** · [158 综合实战与修复闭环](../book/158%20%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98%E4%B8%8E%E4%BF%AE%E5%A4%8D%E9%97%AD%E7%8E%AF.md)　修复了 3 为什么还要测 4？

## 代码审查八级训练

### 读一个符号

圈出赋值、查键和比较。把 score 设为 None，再去掉整个键。交付一张「键是否存在、取值、能否加 10」表。

[003 名字换了去处，旧值还在吗](../book/003%20%E8%B5%8B%E5%80%BC%E4%B8%8E%E5%8F%98%E9%87%8F%E7%BB%91%E5%AE%9A.md) · [019 读懂字典里的缺失字段](../book/019%20%E5%AD%97%E5%85%B8%E5%8F%96%E5%80%BC%E4%B8%8E%E7%BC%BA%E5%A4%B1%E9%94%AE.md)

### 跟一个分支

在坏记录后放一条合法记录，分别预测 continue 和 break 的末次输出。找出真正跳过的行。

[022 多条规则同时成立，先听哪一条](../book/022%20%E6%9D%A1%E4%BB%B6%E5%88%86%E6%94%AF.md) · [023 追踪一份逐渐变长的结果](../book/023%20for%20%E5%BE%AA%E7%8E%AF%E4%B8%8E%E7%AD%9B%E9%80%89.md) · [026 跳过一条，还是结束整次搜索](../book/026%20continue%20%E4%B8%8E%20break.md)

### 跨函数追值

把调用拆成实参、局部名字、返回值三栏。递归每深入一层加一行，返回时从底向上核对。

[029 函数什么时候才开始做事](../book/029%20%E5%87%BD%E6%95%B0%E5%AE%9A%E4%B9%89%E4%B8%8E%E8%B0%83%E7%94%A8.md) · [031 默认列表怎样记住上一位用户](../book/031%20%E5%8F%AF%E5%8F%98%E9%BB%98%E8%AE%A4%E5%8F%82%E6%95%B0.md) · [035 顺着调用栈走完一次递归](../book/035%20%E9%80%92%E5%BD%92%E4%B8%8E%E8%B0%83%E7%94%A8%E6%A0%88.md)

### 读完整文件

从文件末尾的入口开始画调用链。先标出导入时执行的语句，再标出运行时才会触发的操作。

[064 import 之后，当前文件里多了哪个名字？](../book/064%20%E5%AF%BC%E5%85%A5%E4%B8%8E%E5%88%AB%E5%90%8D.md) · [066 入口保护挡住了哪些动作？](../book/066%20%E6%A8%A1%E5%9D%97%E5%AF%BC%E5%85%A5%E4%B8%8E%E5%85%A5%E5%8F%A3%E4%BF%9D%E6%8A%A4.md) · [113 从入口沿函数调用追到数据源](../book/113%20%E8%B0%83%E7%94%A8%E9%93%BE%E4%B8%8E%E6%95%B0%E6%8D%AE%E6%BA%90.md)

### 跨文件读项目

在下方点 answer，再点 search。查到记录后是谁负责挑选引用？把空结果的返回路径也画出来。

[113 从入口沿函数调用追到数据源](../book/113%20%E8%B0%83%E7%94%A8%E9%93%BE%E4%B8%8E%E6%95%B0%E6%8D%AE%E6%BA%90.md) · [121 馆规助手二　先筛出读者能看的资料](../book/121%20%E9%A6%86%E8%A7%84%E8%B5%84%E6%96%99%E6%9D%83%E9%99%90%E7%AD%9B%E9%80%89.md) · [126 馆规助手七　合并代码后再跑一遍验收](../book/126%20%E9%A6%86%E8%A7%84%E5%8A%A9%E6%89%8B%E9%9B%86%E6%88%90%E9%AA%8C%E6%94%B6.md)

### 深入框架

从入口映射找实现，再看签名、回调和状态归并器。给两次连续调用写一个能区分覆盖与追加的断言。

[133 inspect 与调用签名](../book/133%20inspect%20%E4%B8%8E%E8%B0%83%E7%94%A8%E7%AD%BE%E5%90%8D.md) · [135 适配器与依赖注入](../book/135%20%E9%80%82%E9%85%8D%E5%99%A8%E4%B8%8E%E4%BE%9D%E8%B5%96%E6%B3%A8%E5%85%A5.md) · [148 从状态图读懂框架调度](../book/148%20%E4%BB%8E%E7%8A%B6%E6%80%81%E5%9B%BE%E8%AF%BB%E6%87%82%E6%A1%86%E6%9E%B6%E8%B0%83%E5%BA%A6.md) · [156 沿包入口读开源项目](../book/156%20%E6%B2%BF%E5%8C%85%E5%85%A5%E5%8F%A3%E8%AF%BB%E5%BC%80%E6%BA%90%E9%A1%B9%E7%9B%AE.md)

### 审查生成代码

给改动标注目标、输入、写入范围、授权和副作用。改动比较符后，列出所有行为改变的边界输入。

[116 审查 Git Diff 时先找改变行为的符号](../book/116%20Git%20Diff%20%E5%AE%A1%E6%9F%A5.md) · [119 审查工具权限要追到副作用](../book/119%20%E5%B7%A5%E5%85%B7%E6%9D%83%E9%99%90%E4%B8%8E%E5%89%AF%E4%BD%9C%E7%94%A8.md) · [150 用 AST 定位代码修改点](../book/150%20%E7%94%A8%20AST%20%E5%AE%9A%E4%BD%8D%E4%BB%A3%E7%A0%81%E4%BF%AE%E6%94%B9%E7%82%B9.md) · [151 把审批绑定到具体改动](../book/151%20%E6%8A%8A%E5%AE%A1%E6%89%B9%E7%BB%91%E5%AE%9A%E5%88%B0%E5%85%B7%E4%BD%93%E6%94%B9%E5%8A%A8.md)

### 独立验收

先在旧版重现失败，再让错误候选被测试淘汰。提交证据应包括失败样例、修复差异、回归结果和剩余限制。

[117 把缺陷变成一条回归测试](../book/117%20%E8%BE%B9%E7%95%8C%E5%80%BC%E4%B8%8E%E5%9B%9E%E5%BD%92%E6%B5%8B%E8%AF%95.md) · [153 评测集与误放行](../book/153%20%E8%AF%84%E6%B5%8B%E9%9B%86%E4%B8%8E%E8%AF%AF%E6%94%BE%E8%A1%8C.md) · [157 让 AI 改动可以验收](../book/157%20%E8%AE%A9%20AI%20%E6%94%B9%E5%8A%A8%E5%8F%AF%E4%BB%A5%E9%AA%8C%E6%94%B6.md) · [158 综合实战与修复闭环](../book/158%20%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98%E4%B8%8E%E4%BF%AE%E5%A4%8D%E9%97%AD%E7%8E%AF.md)

## 原理拆解

### 从 CPU 到文件

读取文件时，路径先由操作系统解析，字节进入缓冲区，解码后才得到 Python 字符串。把 AπB 编为 UTF-8 后共有 4 个字节。截到第 2 字节时 π 不完整，截到第 3 字节时合法但缺 B。对照两个错误现象。

[007 从源码到字节码，中间发生了什么](../book/007%20%E7%BC%96%E8%AF%91%E4%B8%8E%E5%AD%97%E8%8A%82%E7%A0%81.md) · [127 从内存里的字节到磁盘上的文件](../book/127%20%E4%BB%8E%E5%86%85%E5%AD%98%E9%87%8C%E7%9A%84%E5%AD%97%E8%8A%82%E5%88%B0%E7%A3%81%E7%9B%98%E4%B8%8A%E7%9A%84%E6%96%87%E4%BB%B6.md) · [128 Linux 路径与工作目录](../book/128%20Linux%20%E8%B7%AF%E5%BE%84%E4%B8%8E%E5%B7%A5%E4%BD%9C%E7%9B%AE%E5%BD%95.md) · [129 Linux 管道与进程退出码](../book/129%20Linux%20%E7%AE%A1%E9%81%93%E4%B8%8E%E8%BF%9B%E7%A8%8B%E9%80%80%E5%87%BA%E7%A0%81.md)

### 进程、线程和调用栈

进程拥有自己的地址空间，线程通常共享这个空间，但每条执行路径维护自己的栈。递归返回只移走一个活动帧，外部仍持有的对象可以继续存活。对照序列化副本和浅拷贝的嵌套值。

[035 顺着调用栈走完一次递归](../book/035%20%E9%80%92%E5%BD%92%E4%B8%8E%E8%B0%83%E7%94%A8%E6%A0%88.md) · [085 并发先看谁在等谁](../book/085%20%E4%B8%B2%E8%A1%8C%E4%B8%8E%E5%B9%B6%E5%8F%91.md) · [086 线程池怎样交回多份结果](../book/086%20%E7%BA%BF%E7%A8%8B%E6%B1%A0%E4%B8%8E%E4%BB%BB%E5%8A%A1%E7%BB%93%E6%9E%9C.md) · [087 进程边界和 GIL](../book/087%20%E8%BF%9B%E7%A8%8B%E9%9A%94%E7%A6%BB%E4%B8%8E%20GIL.md)

### 对象身份与回收

用 is 检查身份，用 == 检查相等。画出根到列表的全部路径，删除一条路径后再数一次。CPython 的引用计数处理许多普通对象，循环收集器还要判断环能否从外界抵达。别把回收时机当作关闭文件的保证。

[003 名字换了去处，旧值还在吗](../book/003%20%E8%B5%8B%E5%80%BC%E4%B8%8E%E5%8F%98%E9%87%8F%E7%BB%91%E5%AE%9A.md) · [021 为什么备份也跟着一起变了](../book/021%20%E6%B5%85%E6%8B%B7%E8%B4%9D%E4%B8%8E%E6%B7%B1%E6%8B%B7%E8%B4%9D.md) · [045 是谁把两个会话的历史混在了一起？](../book/045%20%E7%B1%BB%E5%B1%9E%E6%80%A7%E4%B8%8E%E5%AE%9E%E4%BE%8B%E5%B1%9E%E6%80%A7.md) · [132 闭包与字节码取值](../book/132%20%E9%97%AD%E5%8C%85%E4%B8%8E%E5%AD%97%E8%8A%82%E7%A0%81%E5%8F%96%E5%80%BC.md)

### 字节码与闭包

先看外层返回的是值还是函数，再检查内层代码对象的 co_freevars。自由变量名标明运行时还要从外层单元取值。把表达式改成常量后重查，比较含义而非记住某一版操作码。

[007 从源码到字节码，中间发生了什么](../book/007%20%E7%BC%96%E8%AF%91%E4%B8%8E%E5%AD%97%E8%8A%82%E7%A0%81.md) · [034 闭包如何记住上一次调用](../book/034%20%E9%97%AD%E5%8C%85%E4%B8%8E%20nonlocal.md) · [132 闭包与字节码取值](../book/132%20%E9%97%AD%E5%8C%85%E4%B8%8E%E5%AD%97%E8%8A%82%E7%A0%81%E5%8F%96%E5%80%BC.md)

### 链表、树与图

单链表只能沿后继走。树可分叉。图允许多条边到达同一节点，也可能有环。无权图广度优先在首次发现时登记距离并入队，每个节点只入队一次。用邻接表时遍历代价为 O(V + E)。

[017 列表什么时候会原地变化](../book/017%20%E5%88%97%E8%A1%A8%E7%9A%84%E5%8E%9F%E5%9C%B0%E4%BF%AE%E6%94%B9.md) · [020 集合怎样筛出重复和遗漏](../book/020%20%E9%9B%86%E5%90%88%E5%8E%BB%E9%87%8D%E4%B8%8E%E5%B7%AE%E9%9B%86.md) · [090 队列里的任务由谁取走](../book/090%20%E4%BB%BB%E5%8A%A1%E9%98%9F%E5%88%97%E4%B8%8E%E6%B6%88%E8%B4%B9%E8%80%85.md) · [131 队列与最短依赖路径](../book/131%20%E9%98%9F%E5%88%97%E4%B8%8E%E6%9C%80%E7%9F%AD%E4%BE%9D%E8%B5%96%E8%B7%AF%E5%BE%84.md)

### 搜索与排序的成本

一次线性查找最多看 n 项；有序数组二分查找每步缩小一半范围。只查一次时先排序可能更贵。重复查询还要计算维护索引的写入成本。试把未命中值放到数组两端以外。

[040 看懂排序时交给 key 的小函数](../book/040%20lambda%20%E4%B8%8E%E6%8E%92%E5%BA%8F%E9%94%AE.md) · [077 出现最多的工具，和最早出现的工具](../book/077%20Counter%20%E9%A2%91%E6%AC%A1%E7%BB%9F%E8%AE%A1.md) · [083 SQL 语句中的问号由谁填写？](../book/083%20SQL%20%E5%8F%82%E6%95%B0%E7%BB%91%E5%AE%9A.md) · [131 队列与最短依赖路径](../book/131%20%E9%98%9F%E5%88%97%E4%B8%8E%E6%9C%80%E7%9F%AD%E4%BE%9D%E8%B5%96%E8%B7%AF%E5%BE%84.md)

### 生成器、装饰器与描述符

生成器在 yield 处保留局部状态。装饰器在定义时替换名字。函数作为类属性时，描述符协议在实例取值时构造绑定方法。比较 obj.run(x) 与 type(obj).run(obj, x)，再检查包装器是否转交了返回值。

[044 方法调用时，谁替你填上了 self？](../book/044%20%E5%AE%9E%E4%BE%8B%E6%96%B9%E6%B3%95%E4%B8%8E%20self.md) · [051 yield 暂停后，函数从哪里继续？](../book/051%20%E7%94%9F%E6%88%90%E5%99%A8%E4%B8%8E%20yield.md) · [053 装饰器把函数名交给了谁？](../book/053%20%E8%A3%85%E9%A5%B0%E5%99%A8%E4%B8%8E%E5%87%BD%E6%95%B0%E5%8C%85%E8%A3%85.md) · [054 带参数的装饰器，先后创建了什么？](../book/054%20%E5%B8%A6%E5%8F%82%E6%95%B0%E7%9A%84%E8%A3%85%E9%A5%B0%E5%99%A8.md)

### 类从哪里来

类体先执行以建立命名空间，随后元类根据类名、基类和命名空间创建类。默认元类通常是 type。查看 type(Chat) 和 type(Chat())，再联系共享 history 的创建时间。

[043 同一张任务单，为什么要建两个对象？](../book/043%20%E7%B1%BB%E4%B8%8E%E5%AE%9E%E4%BE%8B.md) · [045 是谁把两个会话的历史混在了一起？](../book/045%20%E7%B1%BB%E5%B1%9E%E6%80%A7%E4%B8%8E%E5%AE%9E%E4%BE%8B%E5%B1%9E%E6%80%A7.md) · [046 沿着 super 找下一段实现](../book/046%20%E7%BB%A7%E6%89%BF%E4%B8%8E%20super.md) · [049 抽象类能检查到哪一步？](../book/049%20%E6%8A%BD%E8%B1%A1%E5%9F%BA%E7%B1%BB%E4%B8%8E%E6%8A%BD%E8%B1%A1%E6%96%B9%E6%B3%95.md)

### 取消与清理

协程在允许挂起的点交出执行权。任务被请求取消时可能在后续挂起点收到取消异常。把清理放进 finally，清理后继续传播取消。比较等待总时长、任务结果和资源释放三个指标。

[028 数据没读成功，谁来关掉资源](../book/028%20finally%20%E4%B8%8E%E8%B5%84%E6%BA%90%E9%87%8A%E6%94%BE.md) · [055 with 离开代码块时做了什么？](../book/055%20with%20%E4%B8%8E%E4%B8%8A%E4%B8%8B%E6%96%87%E7%AE%A1%E7%90%86%E5%99%A8.md) · [088 协程对象何时真正开始工作](../book/088%20%E5%8D%8F%E7%A8%8B%E4%B8%8E%20await.md) · [089 用 gather 等待一组任务](../book/089%20gather%20%E5%B9%B6%E5%8F%91%E7%AD%89%E5%BE%85.md)

### 分层与依赖注入

把业务规则写成接收读取器的函数。真实供应商和假响应各实现一层适配器，输出同一结构。先用假读取器测成功、空和超时三条路径，再检查适配器自己的格式错误。

[048 组合：把检索器交给助手](../book/048%20%E5%AF%B9%E8%B1%A1%E7%BB%84%E5%90%88%E4%B8%8E%E5%A7%94%E6%89%98.md) · [061 Protocol 让读者知道调用方需要什么](../book/061%20Protocol%20%E4%B8%8E%E7%BB%93%E6%9E%84%E5%8C%96%E7%B1%BB%E5%9E%8B.md) · [100 先读懂模型调用的边界](../book/100%20%E6%A8%A1%E5%9E%8B%E8%AF%B7%E6%B1%82%E4%B8%8E%E5%93%8D%E5%BA%94.md) · [135 适配器与依赖注入](../book/135%20%E9%80%82%E9%85%8D%E5%99%A8%E4%B8%8E%E4%BE%9D%E8%B5%96%E6%B3%A8%E5%85%A5.md)

### 网络边界

以新建的 HTTPS over TCP 连接为例。域名解析给出地址，TCP 建连，TLS 协商后才发送 HTTP 内容。响应成功只说明当前协议层的结果。正文还需解码、解析和业务校验。

[078 搜索词里也有 &，URL 会怎么拆？](../book/078%20URL%20%E6%9F%A5%E8%AF%A2%E5%8F%82%E6%95%B0%E7%BC%96%E7%A0%81.md) · [079 拆开一份 HTTP 请求，找出真正的发送动作](../book/079%20HTTP%20%E8%AF%B7%E6%B1%82%E6%9E%84%E9%80%A0%E4%B8%8E%E5%8F%91%E9%80%81.md) · [080 收到 200 就能把答案交给用户吗？](../book/080%20HTTP%20%E7%8A%B6%E6%80%81%E4%B8%8E%E5%93%8D%E5%BA%94%E6%A0%A1%E9%AA%8C.md) · [136 流式 API 与消息边界](../book/136%20%E6%B5%81%E5%BC%8F%20API%20%E4%B8%8E%E6%B6%88%E6%81%AF%E8%BE%B9%E7%95%8C.md)

### 字节流、SSE 与 WebSocket

一次读取可含半条或多条消息。按行 JSON 以换行分隔记录。SSE 以空行结束事件，多行 data 要拼接。WebSocket 提供双向消息，协议帧和应用消息也可能不同。不要按网络读取次数计数业务事件。

[079 拆开一份 HTTP 请求，找出真正的发送动作](../book/079%20HTTP%20%E8%AF%B7%E6%B1%82%E6%9E%84%E9%80%A0%E4%B8%8E%E5%8F%91%E9%80%81.md) · [100 先读懂模型调用的边界](../book/100%20%E6%A8%A1%E5%9E%8B%E8%AF%B7%E6%B1%82%E4%B8%8E%E5%93%8D%E5%BA%94.md) · [136 流式 API 与消息边界](../book/136%20%E6%B5%81%E5%BC%8F%20API%20%E4%B8%8E%E6%B6%88%E6%81%AF%E8%BE%B9%E7%95%8C.md) · [140 模型 SDK 的响应适配](../book/140%20%E6%A8%A1%E5%9E%8B%20SDK%20%E7%9A%84%E5%93%8D%E5%BA%94%E9%80%82%E9%85%8D.md)

### 数据库、一致性与连接池

把转账的两次更新放在同一事务，第二步出错就回滚。唯一约束保护编号，事务隔离决定其他会话能看到什么。连接归还池前结束事务，避免下位使用者接手未完成的工作。

[083 SQL 语句中的问号由谁填写？](../book/083%20SQL%20%E5%8F%82%E6%95%B0%E7%BB%91%E5%AE%9A.md) · [084 提交还是撤销？用两次读取看清事务边界](../book/084%20%E4%BA%8B%E5%8A%A1%E6%8F%90%E4%BA%A4%E4%B8%8E%E5%9B%9E%E6%BB%9A.md) · [137 唯一约束与重复写入](../book/137%20%E5%94%AF%E4%B8%80%E7%BA%A6%E6%9D%9F%E4%B8%8E%E9%87%8D%E5%A4%8D%E5%86%99%E5%85%A5.md)

### 从嵌入到注意力

词元编号查出向量。位置信息帮助区分次序。用 QKᵀ 除以键维度的平方根得到缩放分数，应用掩码，再按行 softmax，最后乘 V。把一行权重改成 [1, 0]，检查输出是否等于第一个值向量。

[092 一句话究竟有多少个 Token](../book/092%20%E5%88%86%E8%AF%8D%E4%B8%8E%20Token%20%E7%BC%96%E5%8F%B7.md) · [095 注意力如何把线索混合起来](../book/095%20%E6%B3%A8%E6%84%8F%E5%8A%9B%E6%9C%BA%E5%88%B6.md) · [138 向量形状与嵌入查表](../book/138%20%E5%90%91%E9%87%8F%E5%BD%A2%E7%8A%B6%E4%B8%8E%E5%B5%8C%E5%85%A5%E6%9F%A5%E8%A1%A8.md) · [139 本地推理与输出投影](../book/139%20%E6%9C%AC%E5%9C%B0%E6%8E%A8%E7%90%86%E4%B8%8E%E8%BE%93%E5%87%BA%E6%8A%95%E5%BD%B1.md)

### Transformer 的一层

一种常见结构先归一化再做多头注意力，将输出与原输入相加，再经过归一化、前馈网络和第二次残差相加。检查两个加法的形状是否一致。最后的词表投影才把隐藏向量转为候选得分。

[095 注意力如何把线索混合起来](../book/095%20%E6%B3%A8%E6%84%8F%E5%8A%9B%E6%9C%BA%E5%88%B6.md) · [096 从候选分数到下一步生成](../book/096%20%E6%B8%A9%E5%BA%A6%E4%B8%8E%E7%94%9F%E6%88%90%E6%A6%82%E7%8E%87.md) · [139 本地推理与输出投影](../book/139%20%E6%9C%AC%E5%9C%B0%E6%8E%A8%E7%90%86%E4%B8%8E%E8%BE%93%E5%87%BA%E6%8A%95%E5%BD%B1.md)

### KV 缓存与量化

自回归生成可以保留已处理位置的键和值，下一步只投影新增位置，但仍要读取历史。每层缓存元素约为 2 × 序列长度 × KV 头数 × 每头维度。降低存储精度能省空间，同时引入数值误差，需用固定题集复测。

[093 上下文窗口里的座位怎么分](../book/093%20%E4%B8%8A%E4%B8%8B%E6%96%87%E7%AA%97%E5%8F%A3%E4%B8%8E%E9%A2%84%E7%AE%97.md) · [138 向量形状与嵌入查表](../book/138%20%E5%90%91%E9%87%8F%E5%BD%A2%E7%8A%B6%E4%B8%8E%E5%B5%8C%E5%85%A5%E6%9F%A5%E8%A1%A8.md) · [139 本地推理与输出投影](../book/139%20%E6%9C%AC%E5%9C%B0%E6%8E%A8%E7%90%86%E4%B8%8E%E8%BE%93%E5%87%BA%E6%8A%95%E5%BD%B1.md)

### 规划、上下文与记忆

把任务拆成可验证步骤，给每步分配预算。压缩历史时保留原始目标、未完成事项和证据编号。持久记录以用户、任务和到期时间隔离。用另一位用户和到期边界验证读取逻辑。

[099 Agent 的下一步由谁决定](../book/099%20Agent%20%E5%86%B3%E7%AD%96%E5%BE%AA%E7%8E%AF.md) · [105 记忆、计划与停止条件](../book/105%20%E8%AE%B0%E5%BF%86%E3%80%81%E8%AE%A1%E5%88%92%E4%B8%8E%E5%81%9C%E6%AD%A2%E6%9D%A1%E4%BB%B6.md) · [141 手写 Agent 的观察循环](../book/141%20%E6%89%8B%E5%86%99%20Agent%20%E7%9A%84%E8%A7%82%E5%AF%9F%E5%BE%AA%E7%8E%AF.md) · [142 提示词与上下文取舍](../book/142%20%E6%8F%90%E7%A4%BA%E8%AF%8D%E4%B8%8E%E4%B8%8A%E4%B8%8B%E6%96%87%E5%8F%96%E8%88%8D.md) · [143 长期记忆的隔离与过期](../book/143%20%E9%95%BF%E6%9C%9F%E8%AE%B0%E5%BF%86%E7%9A%84%E9%9A%94%E7%A6%BB%E4%B8%8E%E8%BF%87%E6%9C%9F.md)

### 跨服务恢复与部署

锁定依赖并构建可复现的镜像。持续集成先跑离线回归，再在隔离环境验收。发布时记录版本、请求号、失败率、尾部延迟和回滚条件。模拟一次超时重试，检查回执是否阻止重复写入。

[111 重试、预算和重复扣费](../book/111%20%E9%87%8D%E8%AF%95%E4%B8%8E%E8%B4%B9%E7%94%A8%E9%A2%84%E7%AE%97.md) · [152 检查点与故障恢复](../book/152%20%E6%A3%80%E6%9F%A5%E7%82%B9%E4%B8%8E%E6%95%85%E9%9A%9C%E6%81%A2%E5%A4%8D.md) · [153 评测集与误放行](../book/153%20%E8%AF%84%E6%B5%8B%E9%9B%86%E4%B8%8E%E8%AF%AF%E6%94%BE%E8%A1%8C.md) · [155 部署监控与尾部延迟](../book/155%20%E9%83%A8%E7%BD%B2%E7%9B%91%E6%8E%A7%E4%B8%8E%E5%B0%BE%E9%83%A8%E5%BB%B6%E8%BF%9F.md)

## 核心库精读

前 11 单元精读 Pydantic v2，共用完整的本地示例 [validated_call.py](../frameworks/validated_call.py)

### 01 · 为什么验证

函数注解不会拦截字典里的错误值。沿下方完整示例追踪 raw 到 lookup，在 model_validate 之前记录字段类型，比较校验后得到的对象。

[057 冒号和箭头到底保证了什么？](../book/057%20%E7%B1%BB%E5%9E%8B%E6%8F%90%E7%A4%BA.md) · [063 在边界处，把未知数据变成可信的页数](../book/063%20%E8%BE%93%E5%85%A5%E7%B1%BB%E5%9E%8B%E4%B8%8E%E8%8C%83%E5%9B%B4%E6%A0%A1%E9%AA%8C.md)

### 02 · BaseModel

类体用注解声明字段。Arguments 描述一组工具参数，实例保存某一次调用的值。将 page 键整个删除，再比较明确传入 None 时的错误。

[043 同一张任务单，为什么要建两个对象？](../book/043%20%E7%B1%BB%E4%B8%8E%E5%AE%9E%E4%BE%8B.md) · [062 dataclass 省下的那些方法在哪里？](../book/062%20dataclass%20%E6%95%B0%E6%8D%AE%E7%B1%BB.md)

### 03 · Field

ge 和 le 包含端点，min_length 检查长度。给 page 依次传 0、1、10、11。题目要求 1 到 10，两个边界都必须通过。

[012 边界上的请求能通过吗](../book/012%20%E9%93%BE%E5%BC%8F%E6%AF%94%E8%BE%83%E4%B8%8E%E8%BE%B9%E7%95%8C.md) · [058 可为空与可以省略，是两个问题](../book/058%20%E5%8F%AF%E7%A9%BA%E7%B1%BB%E5%9E%8B%E4%B8%8E%E9%BB%98%E8%AE%A4%E5%80%BC.md)

### 04 · 转换

把字符串 3 交给默认模式，读取结果的类型。验证得到整数不代表发送方发来的就是整数，审计时区分原始输入和规范化结果。

[004 输入框里的 3 为什么会变成 33](../book/004%20%E5%AD%97%E7%AC%A6%E4%B8%B2%E4%B8%8E%E6%95%B4%E6%95%B0%E8%BD%AC%E6%8D%A2.md) · [057 冒号和箭头到底保证了什么？](../book/057%20%E7%B1%BB%E5%9E%8B%E6%8F%90%E7%A4%BA.md)

### 05 · 严格模式

对同一份 Python 字典传 strict=True。分别用字符串 3、整数 3 和布尔值 True 测试 page。此处仅允许中间那个。

[063 在边界处，把未知数据变成可信的页数](../book/063%20%E8%BE%93%E5%85%A5%E7%B1%BB%E5%9E%8B%E4%B8%8E%E8%8C%83%E5%9B%B4%E6%A0%A1%E9%AA%8C.md) · [098 结构化输出要过哪几道检查](../book/098%20%E7%BB%93%E6%9E%84%E5%8C%96%E8%BE%93%E5%87%BA%E6%A0%A1%E9%AA%8C.md)

### 06 · 嵌套模型

Call 描述工具名和参数，args 字段由 Arguments 负责。让 args.page 超界，沿错误位置元组从外层找到叶子字段。

[059 TypedDict 把字典的形状写给人看](../book/059%20TypedDict%20%E4%B8%8E%E5%8F%AF%E9%80%89%E9%94%AE.md) · [101 工具说明书里的必填项](../book/101%20%E5%B7%A5%E5%85%B7%E5%8F%82%E6%95%B0%E4%B8%8E%E5%BF%85%E5%A1%AB%E9%A1%B9.md)

### 07 · 自定义校验

长度为一的空格通过最小长度要求。trim_topic 去除空白后再检查内容，返回规范化的字符串。删掉 return 会破坏这一约定。

[016 把一行配置拆开，再拼成另一种格式](../book/016%20%E5%AD%97%E7%AC%A6%E4%B8%B2%E6%8B%86%E5%88%86%E4%B8%8E%E6%8B%BC%E6%8E%A5.md) · [053 装饰器把函数名交给了谁？](../book/053%20%E8%A3%85%E9%A5%B0%E5%99%A8%E4%B8%8E%E5%87%BD%E6%95%B0%E5%8C%85%E8%A3%85.md)

### 08 · 序列化

model_dump 适合把字段交给 Python 函数，model_dump_json 生成 JSON 文本。把文本交回 model_validate_json 检查往返是否保留本例数据。

[073 JSON 的引号里面装的是什么？](../book/073%20JSON%20%E7%BC%96%E8%A7%A3%E7%A0%81.md) · [101 工具说明书里的必填项](../book/101%20%E5%B7%A5%E5%85%B7%E5%8F%82%E6%95%B0%E4%B8%8E%E5%BF%85%E5%A1%AB%E9%A1%B9.md)

### 09 · 定位异常

提取 errors 中的 loc 和 type，向读者报告字段路径与错误分类。示例只选首项，批量输入应逐项呈现，避免输出敏感原文。

[027 看懂异常如何改变执行路径](../book/027%20%E5%BC%82%E5%B8%B8%E6%8D%95%E8%8E%B7%E4%B8%8E%E5%88%86%E6%94%AF.md) · [115 沿着 Traceback 找到错误现场](../book/115%20Traceback%20%E5%BC%82%E5%B8%B8%E5%AE%9A%E4%BD%8D.md)

### 10 · 追踪实现

用 inspect.getsourcefile(BaseModel) 找本机源码，再阅读 model_validate 的参数和返回路径。遇到底层扩展时记录边界，回到可复现的入参和错误。

[132 闭包与字节码取值](../book/132%20%E9%97%AD%E5%8C%85%E4%B8%8E%E5%AD%97%E8%8A%82%E7%A0%81%E5%8F%96%E5%80%BC.md) · [133 inspect 与调用签名](../book/133%20inspect%20%E4%B8%8E%E8%B0%83%E7%94%A8%E7%AD%BE%E5%90%8D.md) · [156 沿包入口读开源项目](../book/156%20%E6%B2%BF%E5%8C%85%E5%85%A5%E5%8F%A3%E8%AF%BB%E5%BC%80%E6%BA%90%E9%A1%B9%E7%9B%AE.md)

### 11 · 工具分派

有效参数不授予工具权限。把 name 改成 edit，确认通过结构校验后仍被白名单挡住。把额外键放进 args，检查 extra 禁止规则。

[102 从工具名找到可以调用的函数](../book/102%20%E5%B7%A5%E5%85%B7%E6%B3%A8%E5%86%8C%E4%B8%8E%E5%88%86%E6%B4%BE.md) · [145 Skill 清单与工具权限](../book/145%20Skill%20%E6%B8%85%E5%8D%95%E4%B8%8E%E5%B7%A5%E5%85%B7%E6%9D%83%E9%99%90.md)

```python
"""Pydantic v2. Every case stays local. No tools run until validation succeeds."""
import inspect

from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator


class Arguments(BaseModel):
    model_config = ConfigDict(extra="forbid")
    page: int = Field(ge=1, le=10)
    topic: str = Field(min_length=1)

    @field_validator("topic")
    @classmethod
    def trim_topic(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("blank topic")
        return value.strip()


class Call(BaseModel):
    name: str
    args: Arguments


def lookup(topic: str, page: int) -> str:
    return f"{topic} / {page}"


def dispatch(raw):
    call = Call.model_validate(raw, strict=True)
    if call.name != "lookup":
        raise LookupError(call.name)
    return lookup(**call.args.model_dump())


def main():
    sample = {"name": "lookup", "args": {"page": 3, "topic": "  Python "}}
    model = Call.model_validate(sample)
    assert Call.model_validate_json(model.model_dump_json()) == model
    assert Arguments.model_validate({"page": "3", "topic": "A"}).page == 3
    assert inspect.isfunction(BaseModel.model_validate.__func__)
    print(dispatch(sample))
    for change in [{"page": "3"}, {"page": True}, {"page": 11}, {"topic": " "}, {"extra": 1}]:
        try:
            dispatch({"name": "lookup", "args": sample["args"] | change})
        except ValidationError as error:
            issue = error.errors()[0]
            print(".".join(issue["loc"]), issue["type"])
        else:
            raise AssertionError(change)
    try:
        dispatch(sample | {"name": "edit"})
    except LookupError:
        print("blocked")
    else:
        raise AssertionError("tool gate")


if __name__ == "__main__":
    main()
```

### pathlib、json、re

从 Path 读文本，先用 JSON 解析结构，再把正则限定在目标字段。分别注入缺文件、坏 JSON 和字段不匹配，记录最早失败的边界。

[071 用 pathlib 看清路径的最后几段](../book/071%20pathlib%20%E8%B7%AF%E5%BE%84%E8%A7%A3%E6%9E%90.md) · [073 JSON 的引号里面装的是什么？](../book/073%20JSON%20%E7%BC%96%E8%A7%A3%E7%A0%81.md) · [074 从日志里提取编号：匹配到了哪一段？](../book/074%20%E6%AD%A3%E5%88%99%E8%A1%A8%E8%BE%BE%E5%BC%8F%E4%B8%8E%E5%88%86%E7%BB%84.md)

### inspect、ast、dis

从签名看调用约定，从语法树看定义位置，从字节码看实际取值。分别改名和改常量，观察三个视图哪些改变。

[007 从源码到字节码，中间发生了什么](../book/007%20%E7%BC%96%E8%AF%91%E4%B8%8E%E5%AD%97%E8%8A%82%E7%A0%81.md) · [132 闭包与字节码取值](../book/132%20%E9%97%AD%E5%8C%85%E4%B8%8E%E5%AD%97%E8%8A%82%E7%A0%81%E5%8F%96%E5%80%BC.md) · [133 inspect 与调用签名](../book/133%20inspect%20%E4%B8%8E%E8%B0%83%E7%94%A8%E7%AD%BE%E5%90%8D.md) · [150 用 AST 定位代码修改点](../book/150%20%E7%94%A8%20AST%20%E5%AE%9A%E4%BD%8D%E4%BB%A3%E7%A0%81%E4%BF%AE%E6%94%B9%E7%82%B9.md)

### asyncio、logging

为每个任务带上请求号，分别记录创建、首次执行和结束。对照 gather 的结果顺序与日志时间，定位误把完成顺序当返回顺序的代码。

[075 日志明明写了，为什么看不到？](../book/075%20%E6%97%A5%E5%BF%97%E7%BA%A7%E5%88%AB%E4%B8%8E%E8%BF%87%E6%BB%A4.md) · [088 协程对象何时真正开始工作](../book/088%20%E5%8D%8F%E7%A8%8B%E4%B8%8E%20await.md) · [089 用 gather 等待一组任务](../book/089%20gather%20%E5%B9%B6%E5%8F%91%E7%AD%89%E5%BE%85.md)

### dataclasses、TypedDict

只有静态字段约定时读 TypedDict，需要方法、默认工厂和实例行为时读 dataclass。两者都应单独验证外部输入。

[059 TypedDict 把字典的形状写给人看](../book/059%20TypedDict%20%E4%B8%8E%E5%8F%AF%E9%80%89%E9%94%AE.md) · [062 dataclass 省下的那些方法在哪里？](../book/062%20dataclass%20%E6%95%B0%E6%8D%AE%E7%B1%BB.md)

### requests、HTTPX、aiohttp

从会话生命周期追到发送、超时、读取和关闭。对比同步请求与异步上下文管理。让响应返回状态成功的坏 JSON，再取消一个流式任务，检查资源释放。

[079 拆开一份 HTTP 请求，找出真正的发送动作](../book/079%20HTTP%20%E8%AF%B7%E6%B1%82%E6%9E%84%E9%80%A0%E4%B8%8E%E5%8F%91%E9%80%81.md) · [080 收到 200 就能把答案交给用户吗？](../book/080%20HTTP%20%E7%8A%B6%E6%80%81%E4%B8%8E%E5%93%8D%E5%BA%94%E6%A0%A1%E9%AA%8C.md) · [136 流式 API 与消息边界](../book/136%20%E6%B5%81%E5%BC%8F%20API%20%E4%B8%8E%E6%B6%88%E6%81%AF%E8%BE%B9%E7%95%8C.md)

### FastAPI、Uvicorn、WebSocket

区分服务器接收连接、框架路由和业务函数。先查方法与路径，再看模型验证。长连接还需处理断开和剩余任务取消。

[082 路由表如何把路径交给处理函数？](../book/082%20%E8%B7%AF%E7%94%B1%E4%B8%8E%E8%AF%B7%E6%B1%82%E5%88%86%E6%B4%BE.md) · [135 适配器与依赖注入](../book/135%20%E9%80%82%E9%85%8D%E5%99%A8%E4%B8%8E%E4%BE%9D%E8%B5%96%E6%B3%A8%E5%85%A5.md) · [136 流式 API 与消息边界](../book/136%20%E6%B5%81%E5%BC%8F%20API%20%E4%B8%8E%E6%B6%88%E6%81%AF%E8%BE%B9%E7%95%8C.md)

### SQLite、SQLAlchemy、Redis

用 SQLite 例子验证提交和回滚。阅读 ORM 时找到会话和真正的提交位置。缓存用独立编号和过期时间，模拟数据库已更新而缓存仍旧的情况。

[083 SQL 语句中的问号由谁填写？](../book/083%20SQL%20%E5%8F%82%E6%95%B0%E7%BB%91%E5%AE%9A.md) · [084 提交还是撤销？用两次读取看清事务边界](../book/084%20%E4%BA%8B%E5%8A%A1%E6%8F%90%E4%BA%A4%E4%B8%8E%E5%9B%9E%E6%BB%9A.md) · [137 唯一约束与重复写入](../book/137%20%E5%94%AF%E4%B8%80%E7%BA%A6%E6%9D%9F%E4%B8%8E%E9%87%8D%E5%A4%8D%E5%86%99%E5%85%A5.md) · [143 长期记忆的隔离与过期](../book/143%20%E9%95%BF%E6%9C%9F%E8%AE%B0%E5%BF%86%E7%9A%84%E9%9A%94%E7%A6%BB%E4%B8%8E%E8%BF%87%E6%9C%9F.md)

### OpenAI、Anthropic、LiteLLM

先以固定样本模拟文本、工具建议和空结果。让适配器对外提供统一结构，保留原始停止原因，不把工具请求误当普通文本。

[100 先读懂模型调用的边界](../book/100%20%E6%A8%A1%E5%9E%8B%E8%AF%B7%E6%B1%82%E4%B8%8E%E5%93%8D%E5%BA%94.md) · [135 适配器与依赖注入](../book/135%20%E9%80%82%E9%85%8D%E5%99%A8%E4%B8%8E%E4%BE%9D%E8%B5%96%E6%B3%A8%E5%85%A5.md) · [140 模型 SDK 的响应适配](../book/140%20%E6%A8%A1%E5%9E%8B%20SDK%20%E7%9A%84%E5%93%8D%E5%BA%94%E9%80%82%E9%85%8D.md)

### MCP SDK

在 bridge.py 找到初始化、列工具和调用三个等待点。让返回编号与请求不匹配，检查客户端在何处停止，再单独验证工具结果的形状。

[104 沿着 MCP 消息找到真正的工具](../book/104%20MCP%20%E6%B6%88%E6%81%AF%E4%B8%8E%E5%B7%A5%E5%85%B7%E8%B0%83%E7%94%A8.md) · [144 MCP 客户端与服务端分工](../book/144%20MCP%20%E5%AE%A2%E6%88%B7%E7%AB%AF%E4%B8%8E%E6%9C%8D%E5%8A%A1%E7%AB%AF%E5%88%86%E5%B7%A5.md)

### LangChain、LangGraph、Agents SDK

从工具封装、状态节点和运行入口三个角度读调用栈。定位谁拥有重试预算、谁归并消息以及谁真正调用工具。用重复响应测试重复执行。

[099 Agent 的下一步由谁决定](../book/099%20Agent%20%E5%86%B3%E7%AD%96%E5%BE%AA%E7%8E%AF.md) · [141 手写 Agent 的观察循环](../book/141%20%E6%89%8B%E5%86%99%20Agent%20%E7%9A%84%E8%A7%82%E5%AF%9F%E5%BE%AA%E7%8E%AF.md) · [148 从状态图读懂框架调度](../book/148%20%E4%BB%8E%E7%8A%B6%E6%80%81%E5%9B%BE%E8%AF%BB%E6%87%82%E6%A1%86%E6%9E%B6%E8%B0%83%E5%BA%A6.md)

### FAISS、Chroma、Qdrant

固定三条带编号的向量，先手算相似度，再核对检索方向和过滤规则。将最高分文档设为不可见，观察过滤前后的候选数。

[097 Embedding 怎样用方向表达相近](../book/097%20%E5%B5%8C%E5%85%A5%E5%90%91%E9%87%8F%E4%B8%8E%E4%BD%99%E5%BC%A6%E7%9B%B8%E4%BC%BC%E5%BA%A6.md) · [106 RAG 从切出一段完整证据开始](../book/106%20RAG%20%E6%96%87%E6%9C%AC%E5%88%86%E5%9D%97.md) · [107 检索排名为什么会漏掉答案](../book/107%20%E6%A3%80%E7%B4%A2%E6%8E%92%E5%BA%8F%E4%B8%8E%20Top%20K.md) · [146 向量检索与证据门槛](../book/146%20%E5%90%91%E9%87%8F%E6%A3%80%E7%B4%A2%E4%B8%8E%E8%AF%81%E6%8D%AE%E9%97%A8%E6%A7%9B.md)

### Playwright、GitPython

浏览器操作先用唯一性断言，仓库操作先看工作区和差异。给两个同名按钮或两份不同补丁，验证原计划必须重新核对。

[116 审查 Git Diff 时先找改变行为的符号](../book/116%20Git%20Diff%20%E5%AE%A1%E6%9F%A5.md) · [149 浏览器操作与文件预演](../book/149%20%E6%B5%8F%E8%A7%88%E5%99%A8%E6%93%8D%E4%BD%9C%E4%B8%8E%E6%96%87%E4%BB%B6%E9%A2%84%E6%BC%94.md) · [151 把审批绑定到具体改动](../book/151%20%E6%8A%8A%E5%AE%A1%E6%89%B9%E7%BB%91%E5%AE%9A%E5%88%B0%E5%85%B7%E4%BD%93%E6%94%B9%E5%8A%A8.md)

### LibCST、tree-sitter

用包含注释、嵌套函数和同名方法的短文件，对照具体语法树与 AST。记录作用域、节点范围和是否保留原格式。

[150 用 AST 定位代码修改点](../book/150%20%E7%94%A8%20AST%20%E5%AE%9A%E4%BD%8D%E4%BB%A3%E7%A0%81%E4%BF%AE%E6%94%B9%E7%82%B9.md) · [156 沿包入口读开源项目](../book/156%20%E6%B2%BF%E5%8C%85%E5%85%A5%E5%8F%A3%E8%AF%BB%E5%BC%80%E6%BA%90%E9%A1%B9%E7%9B%AE.md)

### pytest、Ruff、mypy、debugpy

分别准备边界失败、未使用导入、错误类型和状态被覆写四个样例，选择回归测试、静态检查、类型检查和断点观察。单项通过不能替代其余检查。

[115 沿着 Traceback 找到错误现场](../book/115%20Traceback%20%E5%BC%82%E5%B8%B8%E5%AE%9A%E4%BD%8D.md) · [117 把缺陷变成一条回归测试](../book/117%20%E8%BE%B9%E7%95%8C%E5%80%BC%E4%B8%8E%E5%9B%9E%E5%BD%92%E6%B5%8B%E8%AF%95.md) · [153 评测集与误放行](../book/153%20%E8%AF%84%E6%B5%8B%E9%9B%86%E4%B8%8E%E8%AF%AF%E6%94%BE%E8%A1%8C.md)

## 编程助手十八站

[steps.py](../projects/assistant/steps.py) · [settings.json](../projects/assistant/settings.json) · [main.py](../projects/assistant/main.py)

从仓库根目录运行，末尾的 1 可替换成 1 到 18。每站可单独运行，共用同一份模块。第 17 站可加 --gui。默认使用固定样本，第 18 站只批准临时副本上的指定候选。

```powershell
python projects/assistant/steps.py 1
python projects/assistant/steps.py 17 --gui
```

### 01 · 第一次响应

返回 Ready，让调用方决定是否打印。删去命令行入口处的 print，观察终端变化。

[001 第一行代码到底由谁来读](../book/001%20%E6%BA%90%E7%A0%81%E3%80%81%E8%A7%A3%E9%87%8A%E5%99%A8%E4%B8%8E%20print%20%E8%BE%93%E5%87%BA.md)

```python
def stage01():
    return "Ready"
```

### 02 · 命令行问题

给问题加首尾空格，检查清洗与展示各在哪一行发生。用 main.py 的位置参数试另一条问题。

[002 读懂一对括号里的请求](../book/002%20%E5%87%BD%E6%95%B0%E8%B0%83%E7%94%A8%E4%B8%8E%E5%AE%9E%E5%8F%82.md) · [029 函数什么时候才开始做事](../book/029%20%E5%87%BD%E6%95%B0%E5%AE%9A%E4%B9%89%E4%B8%8E%E8%B0%83%E7%94%A8.md) · [130 把脚本变成命令行问答](../book/130%20%E6%8A%8A%E8%84%9A%E6%9C%AC%E5%8F%98%E6%88%90%E5%91%BD%E4%BB%A4%E8%A1%8C%E9%97%AE%E7%AD%94.md)

```python
def stage02():
    def answer(question):
        return "Topic: " + question.strip()

    return answer(QUESTION)
```

### 03 · 配置与文件

相对脚本定位 settings.json。把路径改成相对工作目录，为什么换目录后容易失败？

[071 用 pathlib 看清路径的最后几段](../book/071%20pathlib%20%E8%B7%AF%E5%BE%84%E8%A7%A3%E6%9E%90.md) · [073 JSON 的引号里面装的是什么？](../book/073%20JSON%20%E7%BC%96%E8%A7%A3%E7%A0%81.md)

```python
def stage03():
    settings = json.loads(Path(__file__).with_name("settings.json").read_text(encoding="utf-8"))
    if not isinstance(settings.get("question"), str):
        raise ValueError("question")
    return settings["question"]
```

### 04 · 模型适配器

先传入固定响应，观察请求字典和回答提取。真实模型入口在 main.py 的 request_model，默认不访问。

[100 先读懂模型调用的边界](../book/100%20%E6%A8%A1%E5%9E%8B%E8%AF%B7%E6%B1%82%E4%B8%8E%E5%93%8D%E5%BA%94.md) · [135 适配器与依赖注入](../book/135%20%E9%80%82%E9%85%8D%E5%99%A8%E4%B8%8E%E4%BE%9D%E8%B5%96%E6%B3%A8%E5%85%A5.md) · [140 模型 SDK 的响应适配](../book/140%20%E6%A8%A1%E5%9E%8B%20SDK%20%E7%9A%84%E5%93%8D%E5%BA%94%E9%80%82%E9%85%8D.md)

```python
def stage04():
    def ask(text, send):
        return send({"input": text})["answer"]

    def fixture(payload):
        return {"answer": RULE if payload["input"] == QUESTION else "unknown"}

    return ask(stage03(), fixture)
```

### 05 · 流式片段

生成器逐词交回结果。这里按空格切词，只演示增量显示。网络分片与词元边界另见第 136 章。

[051 yield 暂停后，函数从哪里继续？](../book/051%20%E7%94%9F%E6%88%90%E5%99%A8%E4%B8%8E%20yield.md) · [136 流式 API 与消息边界](../book/136%20%E6%B5%81%E5%BC%8F%20API%20%E4%B8%8E%E6%B6%88%E6%81%AF%E8%BE%B9%E7%95%8C.md)

```python
def stage05():
    def stream(text):
        for word in text.split():
            yield word

    chunks = list(stream(stage04()))
    return " · ".join(chunks)
```

### 06 · 决策与观察

第一轮查证据，第二轮提交答复。把预算改成 1，指出未完成的步骤。

[099 Agent 的下一步由谁决定](../book/099%20Agent%20%E5%86%B3%E7%AD%96%E5%BE%AA%E7%8E%AF.md) · [141 手写 Agent 的观察循环](../book/141%20%E6%89%8B%E5%86%99%20Agent%20%E7%9A%84%E8%A7%82%E5%AF%9F%E5%BE%AA%E7%8E%AF.md)

```python
def stage06():
    observation = None
    for turn in range(2):
        if observation is not None:
            return f"turn {turn + 1}: {observation}"
        observation = core.retrieve(QUESTION)
    raise RuntimeError("budget exhausted")
```

### 07 · 工具分派

把工具名换成未注册项，确认提议在查表阶段停止。参数键集合也需检查。

[101 工具说明书里的必填项](../book/101%20%E5%B7%A5%E5%85%B7%E5%8F%82%E6%95%B0%E4%B8%8E%E5%BF%85%E5%A1%AB%E9%A1%B9.md) · [102 从工具名找到可以调用的函数](../book/102%20%E5%B7%A5%E5%85%B7%E6%B3%A8%E5%86%8C%E4%B8%8E%E5%88%86%E6%B4%BE.md)

```python
def stage07():
    tools = {"lookup": core.retrieve}
    proposal = {"name": "lookup", "args": {"question": QUESTION}}
    if proposal["name"] not in tools:
        raise LookupError(proposal["name"])
    if set(proposal["args"]) != {"question"}:
        raise ValueError("arguments")
    return tools[proposal["name"]](**proposal["args"])[1]
```

### 08 · MCP 消息配对

本地样本只演示一次 tools/call。对照 bridge.py 的初始化、列工具、实际调用和错误处理。

[104 沿着 MCP 消息找到真正的工具](../book/104%20MCP%20%E6%B6%88%E6%81%AF%E4%B8%8E%E5%B7%A5%E5%85%B7%E8%B0%83%E7%94%A8.md) · [144 MCP 客户端与服务端分工](../book/144%20MCP%20%E5%AE%A2%E6%88%B7%E7%AB%AF%E4%B8%8E%E6%9C%8D%E5%8A%A1%E7%AB%AF%E5%88%86%E5%B7%A5.md)

```python
def stage08():
    # Local JSON-RPC fixture. The optional stdio transport lives in bridge.py.
    request = {"jsonrpc": "2.0", "id": 8, "method": "tools/call",
               "params": {"name": "lookup", "arguments": {"question": QUESTION}}}

    def respond(message):
        if message["method"] != "tools/call" or message["params"]["name"] != "lookup":
            raise LookupError("operation")
        hit = core.retrieve(**message["params"]["arguments"])
        return {"jsonrpc": "2.0", "id": message["id"],
                "result": {"content": [{"type": "text", "text": json.dumps(hit)}]}}

    reply = respond(request)
    if reply["id"] != request["id"]:
        raise ValueError("mismatched response")
    return reply["result"]["content"][0]["text"]
```

### 09 · Skill 能力声明

将清单需求减去已授予的权限。添加一个未授权的需求，预期在启动前拒绝。

[145 Skill 清单与工具权限](../book/145%20Skill%20%E6%B8%85%E5%8D%95%E4%B8%8E%E5%B7%A5%E5%85%B7%E6%9D%83%E9%99%90.md)

```python
def stage09():
    grants = {"read", "test"}
    missing = core.SKILL["needs"] - grants
    if missing:
        raise PermissionError(sorted(missing))
    return core.SKILL["name"] + ": " + ", ".join(sorted(grants))
```

### 10 · 检索与引用

按关键词检索固定文档，核实编号与原文后再引用。测试同号不同原文。

[106 RAG 从切出一段完整证据开始](../book/106%20RAG%20%E6%96%87%E6%9C%AC%E5%88%86%E5%9D%97.md) · [108 把回答中的出处追到原句](../book/108%20%E5%BC%95%E6%96%87%E4%B8%8E%E5%8E%9F%E6%96%87%E6%A0%B8%E5%AF%B9.md) · [146 向量检索与证据门槛](../book/146%20%E5%90%91%E9%87%8F%E6%A3%80%E7%B4%A2%E4%B8%8E%E8%AF%81%E6%8D%AE%E9%97%A8%E6%A7%9B.md)

```python
def stage10():
    key, text = json.loads(stage08())
    if key not in core.DOCS or core.DOCS[key] != text:
        raise ValueError("stale evidence")
    return f"[{key}] {text}"
```

### 11 · 记忆与隔离

写入临时 SQLite 库并重新打开。这里刻意清理实验库，需要跨次运行的演示可读 main.py 的 memory 参数。

[084 提交还是撤销？用两次读取看清事务边界](../book/084%20%E4%BA%8B%E5%8A%A1%E6%8F%90%E4%BA%A4%E4%B8%8E%E5%9B%9E%E6%BB%9A.md) · [143 长期记忆的隔离与过期](../book/143%20%E9%95%BF%E6%9C%9F%E8%AE%B0%E5%BF%86%E7%9A%84%E9%9A%94%E7%A6%BB%E4%B8%8E%E8%BF%87%E6%9C%9F.md)

```python
def stage11():
    # A temporary on-disk database simulates restarting a process.
    from tempfile import TemporaryDirectory
    from contextlib import closing
    with TemporaryDirectory() as folder:
        filename = Path(folder) / "receipts.db"
        with closing(sqlite3.connect(filename)) as db, db:
            db.execute("CREATE TABLE memo(owner TEXT, note TEXT)")
            db.execute("INSERT INTO memo VALUES(?,?)", ("demo", stage10()))
        with closing(sqlite3.connect(filename)) as reopened:
            return reopened.execute("SELECT note FROM memo WHERE owner=?", ("demo",)).fetchone()[0]
```

### 12 · 多角色交接

规划器交出不可变候选，复核器检查源码和证据。两种角色在同一进程执行，没有调用第二个模型。

[110 多个 Agent 交接时传什么](../book/110%20%E5%A4%9A%20Agent%20%E5%8D%8F%E4%BD%9C%E4%B8%8E%E4%BA%A4%E6%8E%A5.md) · [147 多 Agent 交接与版本冲突](../book/147%20%E5%A4%9A%20Agent%20%E4%BA%A4%E6%8E%A5%E4%B8%8E%E7%89%88%E6%9C%AC%E5%86%B2%E7%AA%81.md)

```python
def stage12():
    @dataclass(frozen=True)
    class Handoff:
        source: str
        evidence: str
        upper: int

    def planner():
        return Handoff(core.SOURCE, stage11(), 3)

    def reviewer(job):
        if job.source != core.SOURCE or job.evidence != "[R1] " + RULE:
            raise ValueError("stale handoff")
        return str(job.upper)

    return "review " + reviewer(planner())
```

### 13 · 识别代码结构

直接查顶层定义，核对函数名和行号，再尝试加入同名的嵌套函数。

[150 用 AST 定位代码修改点](../book/150%20%E7%94%A8%20AST%20%E5%AE%9A%E4%BD%8D%E4%BB%A3%E7%A0%81%E4%BF%AE%E6%94%B9%E7%82%B9.md)

```python
def stage13():
    tree = ast.parse(core.SOURCE)
    definitions = [(node.name, node.lineno) for node in tree.body
                   if isinstance(node, ast.FunctionDef)]
    return repr(definitions)
```

### 14 · 最小差异

将旧代码与候选逐行比较。减号表示旧行，加号表示新行。确认只有上界判断改变。

[116 审查 Git Diff 时先找改变行为的符号](../book/116%20Git%20Diff%20%E5%AE%A1%E6%9F%A5.md)

```python
def stage14():
    from difflib import unified_diff
    old = core.SOURCE
    new = core.candidate(3)
    return "".join(unified_diff(old.splitlines(True), new.splitlines(True),
                                "rule.py", "rule.py")).strip()
```

### 15 · 审批与审计

审批同时绑定文件名、原文和候选。将候选上界换成 4 后同一回执不再有效。

[119 审查工具权限要追到副作用](../book/119%20%E5%B7%A5%E5%85%B7%E6%9D%83%E9%99%90%E4%B8%8E%E5%89%AF%E4%BD%9C%E7%94%A8.md) · [151 把审批绑定到具体改动](../book/151%20%E6%8A%8A%E5%AE%A1%E6%89%B9%E7%BB%91%E5%AE%9A%E5%88%B0%E5%85%B7%E4%BD%93%E6%94%B9%E5%8A%A8.md)

```python
def stage15():
    grant = ("rule.py", core.SOURCE, core.candidate(3))

    def permitted(upper):
        return ("rule.py", core.SOURCE, core.candidate(upper)) == grant

    return f"candidate 4: {permitted(4)}, candidate 3: {permitted(3)}"
```

### 16 · 回归与修复

对照 4 和 3 两份候选。前者错误放行 4，后者通过五个固定输入。禁止候选改测试。

[117 把缺陷变成一条回归测试](../book/117%20%E8%BE%B9%E7%95%8C%E5%80%BC%E4%B8%8E%E5%9B%9E%E5%BD%92%E6%B5%8B%E8%AF%95.md) · [153 评测集与误放行](../book/153%20%E8%AF%84%E6%B5%8B%E9%9B%86%E4%B8%8E%E8%AF%AF%E6%94%BE%E8%A1%8C.md)

```python
def stage16():
    results = []
    for upper in (4, 3):
        ok, reason = core.check(core.candidate(upper))
        results.append(f"{upper}: {reason}")
        if ok:
            break
    return "\n".join(results)
```

### 17 · 桌面预览

默认只打印事件。附加 --gui 可打开桌面预览。按钮允许提出问题和预览差异，不批准写入。

[154 前端与桌面事件的先后顺序](../book/154%20%E5%89%8D%E7%AB%AF%E4%B8%8E%E6%A1%8C%E9%9D%A2%E4%BA%8B%E4%BB%B6%E7%9A%84%E5%85%88%E5%90%8E%E9%A1%BA%E5%BA%8F.md)

```python
def stage17():
    status, events = core.run(QUESTION)
    return display(status, events)

def desktop():
    import tkinter as tk
    from tkinter import ttk
    root = tk.Tk()
    root.title("Py.Read · 1.1")
    prompt = tk.StringVar(value=QUESTION)
    ttk.Entry(root, textvariable=prompt, width=54).pack(fill="x", padx=14, pady=12)
    text = tk.Text(root, width=76, height=18, wrap="word")
    text.pack(fill="both", expand=True, padx=14)

    def preview():
        status, events = core.run(prompt.get())
        text.delete("1.0", "end")
        text.insert("end", display(status, events))
        for name, value in events:
            if name == "diff":
                text.insert("end", "\n\n" + value)

    ttk.Button(root, text="Preview · local demo", command=preview).pack(pady=12)
    root.mainloop()
```

### 18 · 综合验收

对同一任务比较等待复核和批准样例两条轨迹。最后检查工作区，临时副本通过不代表项目已部署。

[157 让 AI 改动可以验收](../book/157%20%E8%AE%A9%20AI%20%E6%94%B9%E5%8A%A8%E5%8F%AF%E4%BB%A5%E9%AA%8C%E6%94%B6.md) · [158 综合实战与修复闭环](../book/158%20%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98%E4%B8%8E%E4%BF%AE%E5%A4%8D%E9%97%AD%E7%8E%AF.md)

```python
def stage18():
    status, events = core.run(QUESTION, approved=("rule.py", core.SOURCE, core.candidate(3)))
    return display(status, events)
```

## 实验索引

- **001**　[003 名字换了去处，旧值还在吗](../book/003%20%E8%B5%8B%E5%80%BC%E4%B8%8E%E5%8F%98%E9%87%8F%E7%BB%91%E5%AE%9A.md) · 两个名字何时分开？ · 可调
- **002**　[023 追踪一份逐渐变长的结果](../book/023%20for%20%E5%BE%AA%E7%8E%AF%E4%B8%8E%E7%AD%9B%E9%80%89.md) · 哪一轮把元素加入结果？ · 可调
- **003**　[035 顺着调用栈走完一次递归](../book/035%20%E9%80%92%E5%BD%92%E4%B8%8E%E8%B0%83%E7%94%A8%E6%A0%88.md) · 递归在哪一层开始返回？ · 可调
- **004**　[021 为什么备份也跟着一起变了](../book/021%20%E6%B5%85%E6%8B%B7%E8%B4%9D%E4%B8%8E%E6%B7%B1%E6%8B%B7%E8%B4%9D.md) · 外层独立为何内层联动？ · 可调
- **005**　[045 是谁把两个会话的历史混在了一起？](../book/045%20%E7%B1%BB%E5%B1%9E%E6%80%A7%E4%B8%8E%E5%AE%9E%E4%BE%8B%E5%B1%9E%E6%80%A7.md) · 会话共享的是哪一份历史？ · 可调
- **006**　[053 装饰器把函数名交给了谁？](../book/053%20%E8%A3%85%E9%A5%B0%E5%99%A8%E4%B8%8E%E5%87%BD%E6%95%B0%E5%8C%85%E8%A3%85.md) · 装饰前后的调用入口相同吗？
- **007**　[089 用 gather 等待一组任务](../book/089%20gather%20%E5%B9%B6%E5%8F%91%E7%AD%89%E5%BE%85.md) · 并发等待节省了多少时间？ · 可调
- **008**　[079 拆开一份 HTTP 请求，找出真正的发送动作](../book/079%20HTTP%20%E8%AF%B7%E6%B1%82%E6%9E%84%E9%80%A0%E4%B8%8E%E5%8F%91%E9%80%81.md) · 请求从构造到返回经过哪些站点？ · 可调
- **009**　[099 Agent 的下一步由谁决定](../book/099%20Agent%20%E5%86%B3%E7%AD%96%E5%BE%AA%E7%8E%AF.md) · 模型建议何时成为工具调用？ · 可调
- **010**　[106 RAG 从切出一段完整证据开始](../book/106%20RAG%20%E6%96%87%E6%9C%AC%E5%88%86%E5%9D%97.md) · 哪段证据会进入回答？ · 可调
- **011**　[126 馆规助手七　合并代码后再跑一遍验收](../book/126%20%E9%A6%86%E8%A7%84%E5%8A%A9%E6%89%8B%E9%9B%86%E6%88%90%E9%AA%8C%E6%94%B6.md) · 跨文件调用经过哪些模块？
- **012**　[129 Linux 管道与进程退出码](../book/129%20Linux%20%E7%AE%A1%E9%81%93%E4%B8%8E%E8%BF%9B%E7%A8%8B%E9%80%80%E5%87%BA%E7%A0%81.md) · 如何区分正常输出与进程失败？
- **013**　[131 队列与最短依赖路径](../book/131%20%E9%98%9F%E5%88%97%E4%B8%8E%E6%9C%80%E7%9F%AD%E4%BE%9D%E8%B5%96%E8%B7%AF%E5%BE%84.md) · 如何沿最少的边到达目标？ · 可调
- **014**　[136 流式 API 与消息边界](../book/136%20%E6%B5%81%E5%BC%8F%20API%20%E4%B8%8E%E6%B6%88%E6%81%AF%E8%BE%B9%E7%95%8C.md) · 分片末尾的半条消息留在哪里？ · 可调
- **015**　[144 MCP 客户端与服务端分工](../book/144%20MCP%20%E5%AE%A2%E6%88%B7%E7%AB%AF%E4%B8%8E%E6%9C%8D%E5%8A%A1%E7%AB%AF%E5%88%86%E5%B7%A5.md) · 乱序响应属于哪个请求？ · 可调
- **016**　[158 综合实战与修复闭环](../book/158%20%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98%E4%B8%8E%E4%BF%AE%E5%A4%8D%E9%97%AD%E7%8E%AF.md) · 修复了 3 为什么还要测 4？ · 可调
- **017**　[001 第一行代码到底由谁来读](../book/001%20%E6%BA%90%E7%A0%81%E3%80%81%E8%A7%A3%E9%87%8A%E5%99%A8%E4%B8%8E%20print%20%E8%BE%93%E5%87%BA.md) · 哪一步才把文字写到屏幕？
- **018**　[002 读懂一对括号里的请求](../book/002%20%E5%87%BD%E6%95%B0%E8%B0%83%E7%94%A8%E4%B8%8E%E5%AE%9E%E5%8F%82.md) · 参数的顺序怎样改变输出？
- **019**　[004 输入框里的 3 为什么会变成 33](../book/004%20%E5%AD%97%E7%AC%A6%E4%B8%B2%E4%B8%8E%E6%95%B4%E6%95%B0%E8%BD%AC%E6%8D%A2.md) · 数字与文本的加号有什么不同？
- **020**　[008 分批任务为什么会漏掉最后一批](../book/008%20%E9%99%A4%E6%B3%95%E3%80%81%E6%95%B4%E9%99%A4%E4%B8%8E%E5%8F%96%E4%BD%99.md) · 最后一批还有几个任务？
- **021**　[009 费用加起来为什么多出一小截](../book/009%20%E6%B5%AE%E7%82%B9%E6%95%B0%E7%B2%BE%E5%BA%A6.md) · 舍入发生在哪一步？
- **022**　[010 日志里究竟有几行文字](../book/010%20%E8%BD%AC%E4%B9%89%E5%AD%97%E7%AC%A6%E4%B8%8E%20repr.md) · 换行符是一个字符还是两个？
- **023**　[011 把变量嵌进一条进度消息](../book/011%20f-string%20%E6%A0%BC%E5%BC%8F%E5%8C%96.md) · 表达式什么时候变成文本？
- **024**　[013 默认值怎么把用户的零次重试改成了三次](../book/013%20%E7%9C%9F%E5%80%BC%E4%B8%8E%E7%9F%AD%E8%B7%AF%E6%B1%82%E5%80%BC.md) · 怎样保留用户设置的零？
- **025**　[014 None、零和空字符串怎样分家](../book/014%20None%20%E4%B8%8E%E7%A9%BA%E5%80%BC%E5%88%A4%E6%96%AD.md) · 空值、零和空串能互换吗？
- **026**　[006 找到脚本真正的启动入口](../book/006%20%E8%84%9A%E6%9C%AC%E5%90%AF%E5%8A%A8%E5%85%A5%E5%8F%A3.md) · 直接启动与导入走哪条路？
- **027**　[012 边界上的请求能通过吗](../book/012%20%E9%93%BE%E5%BC%8F%E6%AF%94%E8%BE%83%E4%B8%8E%E8%BE%B9%E7%95%8C.md) · 边界值会被放行吗？
- **028**　[022 多条规则同时成立，先听哪一条](../book/022%20%E6%9D%A1%E4%BB%B6%E5%88%86%E6%94%AF.md) · 哪个分支最先命中？
- **029**　[025 给 while 循环找到出口](../book/025%20while%20%E5%BE%AA%E7%8E%AF%E4%B8%8E%E9%87%8D%E8%AF%95.md) · 循环在哪一轮停止？
- **030**　[026 跳过一条，还是结束整次搜索](../book/026%20continue%20%E4%B8%8E%20break.md) · 跳过一次还是停止整个搜索？
- **031**　[027 看懂异常如何改变执行路径](../book/027%20%E5%BC%82%E5%B8%B8%E6%8D%95%E8%8E%B7%E4%B8%8E%E5%88%86%E6%94%AF.md) · 异常跳过了哪一行？
- **032**　[028 数据没读成功，谁来关掉资源](../book/028%20finally%20%E4%B8%8E%E8%B5%84%E6%BA%90%E9%87%8A%E6%94%BE.md) · 出错时谁来释放资源？
- **033**　[042 让 match 按消息的形状挑处理方式](../book/042%20match%20%E6%A8%A1%E5%BC%8F%E5%8C%B9%E9%85%8D.md) · 结构匹配选中了哪种消息？
- **034**　[015 用两道切口读懂切片](../book/015%20%E7%B4%A2%E5%BC%95%E4%B8%8E%E5%88%87%E7%89%87.md) · 切片的右端点取到了吗？
- **035**　[016 把一行配置拆开，再拼成另一种格式](../book/016%20%E5%AD%97%E7%AC%A6%E4%B8%B2%E6%8B%86%E5%88%86%E4%B8%8E%E6%8B%BC%E6%8E%A5.md) · 去掉空白后还剩几个字段？
- **036**　[017 列表什么时候会原地变化](../book/017%20%E5%88%97%E8%A1%A8%E7%9A%84%E5%8E%9F%E5%9C%B0%E4%BF%AE%E6%94%B9.md) · 出队顺序为何重要？
- **037**　[018 元组为什么总多一个逗号](../book/018%20%E5%85%83%E7%BB%84%E4%B8%8E%E5%8D%95%E5%85%83%E7%B4%A0%E5%85%83%E7%BB%84.md) · 括号里为什么要有逗号？
- **038**　[019 读懂字典里的缺失字段](../book/019%20%E5%AD%97%E5%85%B8%E5%8F%96%E5%80%BC%E4%B8%8E%E7%BC%BA%E5%A4%B1%E9%94%AE.md) · 缺少评分与评分为空如何区分？ · 可调
- **039**　[020 集合怎样筛出重复和遗漏](../book/020%20%E9%9B%86%E5%90%88%E5%8E%BB%E9%87%8D%E4%B8%8E%E5%B7%AE%E9%9B%86.md) · 还缺哪几个集合成员？
- **040**　[037 把记录做成字典，哪条数据会消失](../book/037%20%E5%AD%97%E5%85%B8%E6%8E%A8%E5%AF%BC%E5%BC%8F%E4%B8%8E%E9%87%8D%E5%A4%8D%E9%94%AE.md) · 重复键留下的是哪条记录？
- **041**　[038 星号怎样接住中间任意多项](../book/038%20%E6%98%9F%E5%8F%B7%E8%A7%A3%E5%8C%85.md) · 星号收到了哪些中间项？
- **042**　[040 看懂排序时交给 key 的小函数](../book/040%20lambda%20%E4%B8%8E%E6%8E%92%E5%BA%8F%E9%94%AE.md) · 排序键改变了什么？
- **043**　[077 出现最多的工具，和最早出现的工具](../book/077%20Counter%20%E9%A2%91%E6%AC%A1%E7%BB%9F%E8%AE%A1.md) · 计数并列时谁在前？
- **044**　[090 队列里的任务由谁取走](../book/090%20%E4%BB%BB%E5%8A%A1%E9%98%9F%E5%88%97%E4%B8%8E%E6%B6%88%E8%B4%B9%E8%80%85.md) · 从队首还是队尾取任务？ · 可调
- **045**　[029 函数什么时候才开始做事](../book/029%20%E5%87%BD%E6%95%B0%E5%AE%9A%E4%B9%89%E4%B8%8E%E8%B0%83%E7%94%A8.md) · 定义函数时会执行函数体吗？
- **046**　[030 位置参数和关键字参数怎样对号入座](../book/030%20%E4%BD%8D%E7%BD%AE%E5%8F%82%E6%95%B0%E4%B8%8E%E5%85%B3%E9%94%AE%E5%AD%97%E5%8F%82%E6%95%B0.md) · 参数如何逐个绑定？
- **047**　[032 收到结果以前，先检查每一条返回路径](../book/032%20return%20%E4%B8%8E%E8%BF%94%E5%9B%9E%E8%B7%AF%E5%BE%84.md) · 哪条路径没有返回值？
- **048**　[034 闭包如何记住上一次调用](../book/034%20%E9%97%AD%E5%8C%85%E4%B8%8E%20nonlocal.md) · 闭包在下次调用时记住了什么？
- **049**　[039 读懂工具调用里的星号和双星号](../book/039%20%E5%8F%AF%E5%8F%98%E5%8F%82%E6%95%B0%E4%B8%8E%E5%8F%82%E6%95%B0%E8%A7%A3%E5%8C%85.md) · 双星号如何展开关键字参数？
- **050**　[051 yield 暂停后，函数从哪里继续？](../book/051%20%E7%94%9F%E6%88%90%E5%99%A8%E4%B8%8E%20yield.md) · 第二次取值从哪里继续？
- **051**　[054 带参数的装饰器，先后创建了什么？](../book/054%20%E5%B8%A6%E5%8F%82%E6%95%B0%E7%9A%84%E8%A3%85%E9%A5%B0%E5%99%A8.md) · 装饰器工厂先执行哪一层？
- **052**　[133 inspect 与调用签名](../book/133%20inspect%20%E4%B8%8E%E8%B0%83%E7%94%A8%E7%AD%BE%E5%90%8D.md) · 签名绑定会提前拒绝什么？
- **053**　[031 默认列表怎样记住上一位用户](../book/031%20%E5%8F%AF%E5%8F%98%E9%BB%98%E8%AE%A4%E5%8F%82%E6%95%B0.md) · 默认参数为何留有旧内容？
- **054**　[033 同一个名字在函数内外指向谁](../book/033%20%E5%8F%98%E9%87%8F%E4%BD%9C%E7%94%A8%E5%9F%9F.md) · 同名变量究竟在第几层？
- **055**　[050 for 背后的两步：取迭代器，再取下一项](../book/050%20%E8%BF%AD%E4%BB%A3%E5%99%A8%E4%B8%8E%20next.md) · 迭代器何时耗尽？
- **056**　[052 惰性流水线会记住旧条件吗？](../book/052%20%E7%94%9F%E6%88%90%E5%99%A8%E8%A1%A8%E8%BE%BE%E5%BC%8F%E4%B8%8E%E6%83%B0%E6%80%A7%E6%B1%82%E5%80%BC.md) · 惰性求值读取的是新值吗？
- **057**　[070 重复导入为何没有重新创建模块？](../book/070%20%E6%A8%A1%E5%9D%97%E7%BC%93%E5%AD%98.md) · 缓存中保存了哪个模块？
- **058**　[127 从内存里的字节到磁盘上的文件](../book/127%20%E4%BB%8E%E5%86%85%E5%AD%98%E9%87%8C%E7%9A%84%E5%AD%97%E8%8A%82%E5%88%B0%E7%A3%81%E7%9B%98%E4%B8%8A%E7%9A%84%E6%96%87%E4%BB%B6.md) · 字节写入后从哪里读回？
- **059**　[132 闭包与字节码取值](../book/132%20%E9%97%AD%E5%8C%85%E4%B8%8E%E5%AD%97%E8%8A%82%E7%A0%81%E5%8F%96%E5%80%BC.md) · 自由变量从哪个单元取值？ · 可调
- **060**　[043 同一张任务单，为什么要建两个对象？](../book/043%20%E7%B1%BB%E4%B8%8E%E5%AE%9E%E4%BE%8B.md) · 两个实例的状态会相互影响吗？
- **061**　[044 方法调用时，谁替你填上了 self？](../book/044%20%E5%AE%9E%E4%BE%8B%E6%96%B9%E6%B3%95%E4%B8%8E%20self.md) · 谁传入了 self？
- **062**　[046 沿着 super 找下一段实现](../book/046%20%E7%BB%A7%E6%89%BF%E4%B8%8E%20super.md) · super 接下来调用谁？
- **063**　[047 同一句调用，换个对象就换了行为](../book/047%20%E5%A4%9A%E6%80%81%E4%B8%8E%E6%96%B9%E6%B3%95%E8%B0%83%E7%94%A8.md) · 同一次调用为何返回不同内容？
- **064**　[048 组合：把检索器交给助手](../book/048%20%E5%AF%B9%E8%B1%A1%E7%BB%84%E5%90%88%E4%B8%8E%E5%A7%94%E6%89%98.md) · 检索器是在何处装配的？
- **065**　[049 抽象类能检查到哪一步？](../book/049%20%E6%8A%BD%E8%B1%A1%E5%9F%BA%E7%B1%BB%E4%B8%8E%E6%8A%BD%E8%B1%A1%E6%96%B9%E6%B3%95.md) · 哪些类不能被实例化？
- **066**　[056 看见 len 和 if，别漏读类里的双下划线](../book/056%20%E7%89%B9%E6%AE%8A%E6%96%B9%E6%B3%95%E4%B8%8E%E7%9C%9F%E5%80%BC%E5%88%A4%E6%96%AD.md) · 真假测试触发了哪个方法？
- **067**　[085 并发先看谁在等谁](../book/085%20%E4%B8%B2%E8%A1%8C%E4%B8%8E%E5%B9%B6%E5%8F%91.md) · 哪些步骤可以同时等待？
- **068**　[086 线程池怎样交回多份结果](../book/086%20%E7%BA%BF%E7%A8%8B%E6%B1%A0%E4%B8%8E%E4%BB%BB%E5%8A%A1%E7%BB%93%E6%9E%9C.md) · 任务提交顺序等于结束顺序吗？
- **069**　[087 进程边界和 GIL](../book/087%20%E8%BF%9B%E7%A8%8B%E9%9A%94%E7%A6%BB%E4%B8%8E%20GIL.md) · 进程间共享了什么？
- **070**　[088 协程对象何时真正开始工作](../book/088%20%E5%8D%8F%E7%A8%8B%E4%B8%8E%20await.md) · 创建协程会开始执行吗？
- **071**　[091 丢失更新是怎样发生的](../book/091%20%E7%AB%9E%E6%80%81%E6%9D%A1%E4%BB%B6%E4%B8%8E%E4%B8%A2%E5%A4%B1%E6%9B%B4%E6%96%B0.md) · 两次写入为何只增加一次？ · 可调
- **072**　[111 重试、预算和重复扣费](../book/111%20%E9%87%8D%E8%AF%95%E4%B8%8E%E8%B4%B9%E7%94%A8%E9%A2%84%E7%AE%97.md) · 超时后重试会重复扣费吗？
- **073**　[147 多 Agent 交接与版本冲突](../book/147%20%E5%A4%9A%20Agent%20%E4%BA%A4%E6%8E%A5%E4%B8%8E%E7%89%88%E6%9C%AC%E5%86%B2%E7%AA%81.md) · 并行交接时哪个版本会被拒绝？
- **074**　[152 检查点与故障恢复](../book/152%20%E6%A3%80%E6%9F%A5%E7%82%B9%E4%B8%8E%E6%95%85%E9%9A%9C%E6%81%A2%E5%A4%8D.md) · 恢复任务时从哪里继续？
- **075**　[154 前端与桌面事件的先后顺序](../book/154%20%E5%89%8D%E7%AB%AF%E4%B8%8E%E6%A1%8C%E9%9D%A2%E4%BA%8B%E4%BB%B6%E7%9A%84%E5%85%88%E5%90%8E%E9%A1%BA%E5%BA%8F.md) · 旧响应如何覆盖新界面？
- **076**　[078 搜索词里也有 &，URL 会怎么拆？](../book/078%20URL%20%E6%9F%A5%E8%AF%A2%E5%8F%82%E6%95%B0%E7%BC%96%E7%A0%81.md) · 查询词里的特殊字符去了哪里？
- **077**　[080 收到 200 就能把答案交给用户吗？](../book/080%20HTTP%20%E7%8A%B6%E6%80%81%E4%B8%8E%E5%93%8D%E5%BA%94%E6%A0%A1%E9%AA%8C.md) · 状态码成功时正文一定有效吗？
- **078**　[081 翻到空页，检索就结束了吗？](../book/081%20%E6%B8%B8%E6%A0%87%E5%88%86%E9%A1%B5%E4%B8%8E%E7%BB%88%E6%AD%A2%E6%9D%A1%E4%BB%B6.md) · 遇到空页还能继续翻页吗？
- **079**　[082 路由表如何把路径交给处理函数？](../book/082%20%E8%B7%AF%E7%94%B1%E4%B8%8E%E8%AF%B7%E6%B1%82%E5%88%86%E6%B4%BE.md) · 路径由谁分派到函数？
- **080**　[100 先读懂模型调用的边界](../book/100%20%E6%A8%A1%E5%9E%8B%E8%AF%B7%E6%B1%82%E4%B8%8E%E5%93%8D%E5%BA%94.md) · 模型请求从哪里离开程序？ · 可调
- **081**　[140 模型 SDK 的响应适配](../book/140%20%E6%A8%A1%E5%9E%8B%20SDK%20%E7%9A%84%E5%93%8D%E5%BA%94%E9%80%82%E9%85%8D.md) · 两种响应如何适配成一份文本？ · 可调
- **082**　[083 SQL 语句中的问号由谁填写？](../book/083%20SQL%20%E5%8F%82%E6%95%B0%E7%BB%91%E5%AE%9A.md) · 值什么时候绑定到问号？ · 可调
- **083**　[084 提交还是撤销？用两次读取看清事务边界](../book/084%20%E4%BA%8B%E5%8A%A1%E6%8F%90%E4%BA%A4%E4%B8%8E%E5%9B%9E%E6%BB%9A.md) · 提交和回滚分别留下什么？ · 可调
- **084**　[137 唯一约束与重复写入](../book/137%20%E5%94%AF%E4%B8%80%E7%BA%A6%E6%9D%9F%E4%B8%8E%E9%87%8D%E5%A4%8D%E5%86%99%E5%85%A5.md) · 相同编号写入两次会怎样？ · 可调
- **085**　[143 长期记忆的隔离与过期](../book/143%20%E9%95%BF%E6%9C%9F%E8%AE%B0%E5%BF%86%E7%9A%84%E9%9A%94%E7%A6%BB%E4%B8%8E%E8%BF%87%E6%9C%9F.md) · 过期记录对谁可见？
- **086**　[118 用缓存统计定位重复计算](../book/118%20%E7%BC%93%E5%AD%98%E5%91%BD%E4%B8%AD%E4%B8%8E%E6%80%A7%E8%83%BD%E5%88%86%E6%9E%90.md) · 缓存命中省下了几次计算？
- **087**　[155 部署监控与尾部延迟](../book/155%20%E9%83%A8%E7%BD%B2%E7%9B%91%E6%8E%A7%E4%B8%8E%E5%B0%BE%E9%83%A8%E5%BB%B6%E8%BF%9F.md) · 哪一个样本决定尾部延迟？
- **088**　[092 一句话究竟有多少个 Token](../book/092%20%E5%88%86%E8%AF%8D%E4%B8%8E%20Token%20%E7%BC%96%E5%8F%B7.md) · 分词怎样改变编号序列？ · 可调
- **089**　[093 上下文窗口里的座位怎么分](../book/093%20%E4%B8%8A%E4%B8%8B%E6%96%87%E7%AA%97%E5%8F%A3%E4%B8%8E%E9%A2%84%E7%AE%97.md) · 窗口里还能放下多少内容？ · 可调
- **090**　[094 提示词在发送前是什么样](../book/094%20%E6%8F%90%E7%A4%BA%E8%AF%8D%E7%BB%84%E8%A3%85.md) · 最终发出的提示包含了什么？
- **091**　[095 注意力如何把线索混合起来](../book/095%20%E6%B3%A8%E6%84%8F%E5%8A%9B%E6%9C%BA%E5%88%B6.md) · 混合后的信息来自哪些位置？ · 可调
- **092**　[096 从候选分数到下一步生成](../book/096%20%E6%B8%A9%E5%BA%A6%E4%B8%8E%E7%94%9F%E6%88%90%E6%A6%82%E7%8E%87.md) · 温度如何改变抽样分布？ · 可调
- **093**　[097 Embedding 怎样用方向表达相近](../book/097%20%E5%B5%8C%E5%85%A5%E5%90%91%E9%87%8F%E4%B8%8E%E4%BD%99%E5%BC%A6%E7%9B%B8%E4%BC%BC%E5%BA%A6.md) · 向量方向与长度有何区别？ · 可调
- **094**　[098 结构化输出要过哪几道检查](../book/098%20%E7%BB%93%E6%9E%84%E5%8C%96%E8%BE%93%E5%87%BA%E6%A0%A1%E9%AA%8C.md) · 结构化结果在哪里被拒绝？
- **095**　[138 向量形状与嵌入查表](../book/138%20%E5%90%91%E9%87%8F%E5%BD%A2%E7%8A%B6%E4%B8%8E%E5%B5%8C%E5%85%A5%E6%9F%A5%E8%A1%A8.md) · 一个编号如何查到整行向量？ · 可调
- **096**　[139 本地推理与输出投影](../book/139%20%E6%9C%AC%E5%9C%B0%E6%8E%A8%E7%90%86%E4%B8%8E%E8%BE%93%E5%87%BA%E6%8A%95%E5%BD%B1.md) · 哪个候选的得分最高？ · 可调
- **097**　[142 提示词与上下文取舍](../book/142%20%E6%8F%90%E7%A4%BA%E8%AF%8D%E4%B8%8E%E4%B8%8A%E4%B8%8B%E6%96%87%E5%8F%96%E8%88%8D.md) · 提示过长时保留哪一段？
- **098**　[101 工具说明书里的必填项](../book/101%20%E5%B7%A5%E5%85%B7%E5%8F%82%E6%95%B0%E4%B8%8E%E5%BF%85%E5%A1%AB%E9%A1%B9.md) · 缺少必填参数还能执行吗？
- **099**　[102 从工具名找到可以调用的函数](../book/102%20%E5%B7%A5%E5%85%B7%E6%B3%A8%E5%86%8C%E4%B8%8E%E5%88%86%E6%B4%BE.md) · 未知工具名能否执行？
- **100**　[103 结果回填为什么需要调用编号](../book/103%20%E8%B0%83%E7%94%A8%E7%BC%96%E5%8F%B7%E4%B8%8E%E7%BB%93%E6%9E%9C%E5%9B%9E%E5%A1%AB.md) · 回填结果时为什么要带编号？
- **101**　[104 沿着 MCP 消息找到真正的工具](../book/104%20MCP%20%E6%B6%88%E6%81%AF%E4%B8%8E%E5%B7%A5%E5%85%B7%E8%B0%83%E7%94%A8.md) · 客户端将工具名传给了谁？
- **102**　[105 记忆、计划与停止条件](../book/105%20%E8%AE%B0%E5%BF%86%E3%80%81%E8%AE%A1%E5%88%92%E4%B8%8E%E5%81%9C%E6%AD%A2%E6%9D%A1%E4%BB%B6.md) · 停止条件在哪一轮生效？
- **103**　[107 检索排名为什么会漏掉答案](../book/107%20%E6%A3%80%E7%B4%A2%E6%8E%92%E5%BA%8F%E4%B8%8E%20Top%20K.md) · 排名第一的文档就是答案吗？
- **104**　[108 把回答中的出处追到原句](../book/108%20%E5%BC%95%E6%96%87%E4%B8%8E%E5%8E%9F%E6%96%87%E6%A0%B8%E5%AF%B9.md) · 引用可以追到原文吗？
- **105**　[109 状态机怎样挡住越级操作](../book/109%20%E7%8A%B6%E6%80%81%E6%9C%BA%E4%B8%8E%E7%8A%B6%E6%80%81%E8%BD%AC%E7%A7%BB.md) · 允许跳过中间状态吗？
- **106**　[110 多个 Agent 交接时传什么](../book/110%20%E5%A4%9A%20Agent%20%E5%8D%8F%E4%BD%9C%E4%B8%8E%E4%BA%A4%E6%8E%A5.md) · 下一位协作者收到了什么？
- **107**　[141 手写 Agent 的观察循环](../book/141%20%E6%89%8B%E5%86%99%20Agent%20%E7%9A%84%E8%A7%82%E5%AF%9F%E5%BE%AA%E7%8E%AF.md) · 观察结果如何改变下一次决策？
- **108**　[145 Skill 清单与工具权限](../book/145%20Skill%20%E6%B8%85%E5%8D%95%E4%B8%8E%E5%B7%A5%E5%85%B7%E6%9D%83%E9%99%90.md) · 清单允许了哪些工具？
- **109**　[146 向量检索与证据门槛](../book/146%20%E5%90%91%E9%87%8F%E6%A3%80%E7%B4%A2%E4%B8%8E%E8%AF%81%E6%8D%AE%E9%97%A8%E6%A7%9B.md) · 证据不足时会返回什么？
- **110**　[115 沿着 Traceback 找到错误现场](../book/115%20Traceback%20%E5%BC%82%E5%B8%B8%E5%AE%9A%E4%BD%8D.md) · 异常最初在哪一行出现？
- **111**　[116 审查 Git Diff 时先找改变行为的符号](../book/116%20Git%20Diff%20%E5%AE%A1%E6%9F%A5.md) · 哪一个符号改变了行为？
- **112**　[117 把缺陷变成一条回归测试](../book/117%20%E8%BE%B9%E7%95%8C%E5%80%BC%E4%B8%8E%E5%9B%9E%E5%BD%92%E6%B5%8B%E8%AF%95.md) · 怎样写一个能复现缺陷的测试？
- **113**　[150 用 AST 定位代码修改点](../book/150%20%E7%94%A8%20AST%20%E5%AE%9A%E4%BD%8D%E4%BB%A3%E7%A0%81%E4%BF%AE%E6%94%B9%E7%82%B9.md) · 语法树指向哪处改动？
- **114**　[151 把审批绑定到具体改动](../book/151%20%E6%8A%8A%E5%AE%A1%E6%89%B9%E7%BB%91%E5%AE%9A%E5%88%B0%E5%85%B7%E4%BD%93%E6%94%B9%E5%8A%A8.md) · 批准旧补丁可以放行新补丁吗？
- **115**　[157 让 AI 改动可以验收](../book/157%20%E8%AE%A9%20AI%20%E6%94%B9%E5%8A%A8%E5%8F%AF%E4%BB%A5%E9%AA%8C%E6%94%B6.md) · 验收标准覆盖了哪些边界？
