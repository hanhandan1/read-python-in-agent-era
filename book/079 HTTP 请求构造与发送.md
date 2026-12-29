[English](../en/book/079%20When%20is%20an%20HTTP%20request%20actually%20sent.md) · [← 第 78 章](078%20URL%20查询参数编码.md)　 /　 [全书目录](../SUMMARY.md)　 /　 [第 80 章 →](080%20HTTP%20状态与响应校验.md)

第 12 篇　网络请求与数据库　 ·　全书 79 / 158

# 079　拆开一份 HTTP 请求，找出真正的发送动作

先复习 · [072 文本读到一半，下一次 read 从哪儿开始？](072%20%E6%96%87%E6%9C%AC%E7%BC%96%E7%A0%81%E4%B8%8E%E8%AF%BB%E5%8F%96%E4%BD%8D%E7%BD%AE.md) · [078 搜索词里也有 &，URL 会怎么拆？](078%20URL%20%E6%9F%A5%E8%AF%A2%E5%8F%82%E6%95%B0%E7%BC%96%E7%A0%81.md)


见到一个接口地址不代表程序已经联网。HTTP 请求通常包含方法、目标、请求头和可选的正文。方法说明想做什么，目标说明交给哪个资源，头部提供内容类型等元信息。正文可以携带序列化后的数据。这里用标准库创建一个 Request 对象，然后逐项检查它。实际发送还要把请求交给发送器，本例故意停在构造阶段，让你离线核对调用方准备提交的内容。

## 先读一遍，猜猜会发生什么

[原例源码](../examples/079.py) · [离线单步回放说明](../visualizations/README.md) · [图解实验 8](../visualizations/README.md#lab8)


```python
from urllib.request import Request
import json
payload = json.dumps({"title": "书"}, ensure_ascii=False)
body = payload.encode("utf-8")
req = Request("https://example.invalid/notes", data=body, method="POST")
req.add_header("Content-Type", "application/json")
print(req.get_method(), req.selector)
print(len(payload), len(req.data))
```


## 逐行精读

| 行 | 读到的代码 | 这一行在做什么 |
| ---: | --- | --- |
| 1 | `from urllib.request import Request` | 引入请求对象的构造工具，单独构造不会发送 |
| 2 | `import json` | 用标准格式把字典转换为文本 |
| 3 | `payload = json.dumps({"title": "书"}, ensure_ascii=False)` | 保留汉字，便于比较字符和字节 |
| 4 | `body = payload.encode("utf-8")` | 把文本转成请求正文需要的字节 |
| 5 | `req = Request("https://example.invalid/notes", data=body, method="POST")` | 给目标地址安排一次提交操作 |
| 6 | `req.add_header("Content-Type", "application/json")` | 标明正文采用 JSON 格式 |
| 7 | `print(req.get_method(), req.selector)` | 查看准备使用的方法和目标路径 |
| 8 | `print(len(payload), len(req.data))` | 对照文本字符数和实际正文的字节数 |

**运行输出**

```text
POST /notes
14 16
```


<details><summary>对照执行顺序 · 数字代表行号</summary>

`1 → 2 → 3 → 4 → 5 → 6 → 7 → 8`

记录的是主线程在这份源码中触发的 Python 行事件。重复行可能来自循环、函数调用或一次表达式里的多次求值。库内部和其他线程没有列在这里。

</details>

### 这一段用到的知识

- `from`　指明从哪个模块取名字。跟在 yield 后表示委托迭代，跟在 raise 后表示异常来源。 [↗ 005](005%20import%20与标准库.md)
- `.`　按名称取得属性或方法。方法后跟括号才会发起调用。 [↗ 005](005%20import%20与标准库.md)
- `import`　加载模块并绑定名字，导入时可能运行模块顶层代码。 [↗ 005](005%20import%20与标准库.md)
- `Request`　构造请求对象，稍后可交给发送函数，单独构造时没有网络往返。 [↗ 079](079%20HTTP%20请求构造与发送.md)
- `=`　在赋值语句中先算右边，再把结果交给左边。参数表里还可指定默认值或按名称传参。 [↗ 003](003%20赋值与变量绑定.md)
- `dumps`　将对象序列化。json 生成文本，pickle 生成二进制数据。 [↗ 073](073%20JSON%20编解码.md)
- `()`　紧跟可调用对象，表示调用，里面是实参。也能给表达式分组、写元组，或列出函数形参。 [↗ 001](001%20源码、解释器与%20print%20输出.md)
- `{}`　空花括号建字典，有键值对时也建字典。只列元素则建集合。 [↗ 019](019%20字典取值与缺失键.md)
- `引号`　标出字符串的边界。外层引号本身通常不属于内容，空字符串长度为零。 [↗ 001](001%20源码、解释器与%20print%20输出.md)
- `:`　可引出缩进块，也可分开字典键值、标出切片边界或引出类型标注。 [↗ 006](006%20脚本启动入口.md)
- `,`　隔开多个参数或元素。单元素元组需要尾逗号。 [↗ 002](002%20函数调用与实参.md)
- `ensure_ascii`　控制 JSON 输出是否把非 ASCII 字符转成转义形式，不改变原始字段含义。 [↗ 073](073%20JSON%20编解码.md)
- `False`　布尔值假。字符串 "False" 有内容，放进条件里反而是真。 [↗ 012](012%20链式比较与边界.md)
- `encode`　按编码把字符串变成字节，接收端需要用相应的解码方式。 [↗ 072](072%20文本编码与读取位置.md)
- `add_header`　给请求补上一个请求头，描述内容类型等信息。 [↗ 079](079%20HTTP%20请求构造与发送.md)
- `print`　把参数转成可读文字输出，默认用空格分隔，末尾换行。屏幕上的字与函数交回的值要分开看。 [↗ 001](001%20源码、解释器与%20print%20输出.md)
- `get_method`　查看请求对象准备使用的 HTTP 方法。 [↗ 079](079%20HTTP%20请求构造与发送.md)
- `len`　取元素个数，字符串按 Unicode 码点计数，字节串按字节计数。 [↗ 010](010%20转义字符与%20repr.md)

## 为什么这样写

把创建请求和发送请求分开，测试时就能直接核对目标、方法和内容。高层客户端也能替你完成 JSON 编码，使用时要确认接口接收的是对象还是已生成的文本。Content-Type 只描述正文格式，不能替你将任意字符串转换成合法 JSON。

**顺手复习**　[012 边界上的请求能通过吗](012%20链式比较与边界.md) · [072 文本读到一半，下一次 read 从哪儿开始？](072%20文本编码与读取位置.md) · [010 日志里究竟有几行文字](010%20转义字符与%20repr.md)

## 换个条件再读一遍

改用 ASCII 转义表示汉字，方法和路径会改变吗？两种长度有什么关系？　[打开练习文件](../exercises/079.py)


```python
from urllib.request import Request
import json
payload = json.dumps({"title": "书"}, ensure_ascii=True)
body = payload.encode("utf-8")
req = Request("https://example.invalid/notes", data=body, method="POST")
req.add_header("Content-Type", "application/json")
print(req.get_method(), req.selector)
print(len(payload), len(req.data))
```


<details><summary>先预测，再展开看改动、输出和解析</summary>

下面减号表示拿掉的旧行，加号表示加入的新行。


```diff
-payload = json.dumps({"title": "书"}, ensure_ascii=False)
+payload = json.dumps({"title": "书"}, ensure_ascii=True)
```


**运行输出**

```text
POST /notes
19 19
```


方法仍为 POST，路径仍为 /notes。汉字变成由反斜杠、字母 u 和四个十六进制数字组成的转义文本，正文现在只含 ASCII 字符，UTF-8 字节数与字符数相同。

改动版的实际行序为 `1 → 2 → 3 → 4 → 5 → 6 → 7 → 8`。

**逐行核对改动版**

- 第 1 行　接着执行第 2 行。　Request → 类 Request
- 第 2 行　接着执行第 3 行。
- 第 3 行　改动行。接着执行第 4 行。　payload → '{"title": "\\u4e66"}'
- 第 4 行　接着执行第 5 行。　body → b'{"title": "\\u4e66"}'
- 第 5 行　接着执行第 6 行。　req → &lt;Request>
- 第 6 行　接着执行第 7 行。
- 第 7 行　接着执行第 8 行。　输出 'POST /notes\n'
- 第 8 行　随后结束。　输出 '19 19'

**再认一遍这里的知识点**

- `from`　指明从哪个模块取名字。跟在 yield 后表示委托迭代，跟在 raise 后表示异常来源。 [↗ 005](005%20import%20与标准库.md)
- `.`　按名称取得属性或方法。方法后跟括号才会发起调用。 [↗ 005](005%20import%20与标准库.md)
- `import`　加载模块并绑定名字，导入时可能运行模块顶层代码。 [↗ 005](005%20import%20与标准库.md)
- `Request`　构造请求对象，稍后可交给发送函数，单独构造时没有网络往返。 [↗ 079](079%20HTTP%20请求构造与发送.md)
- `=`　在赋值语句中先算右边，再把结果交给左边。参数表里还可指定默认值或按名称传参。 [↗ 003](003%20赋值与变量绑定.md)
- `dumps`　将对象序列化。json 生成文本，pickle 生成二进制数据。 [↗ 073](073%20JSON%20编解码.md)
- `()`　紧跟可调用对象，表示调用，里面是实参。也能给表达式分组、写元组，或列出函数形参。 [↗ 001](001%20源码、解释器与%20print%20输出.md)
- `{}`　空花括号建字典，有键值对时也建字典。只列元素则建集合。 [↗ 019](019%20字典取值与缺失键.md)
- `引号`　标出字符串的边界。外层引号本身通常不属于内容，空字符串长度为零。 [↗ 001](001%20源码、解释器与%20print%20输出.md)
- `:`　可引出缩进块，也可分开字典键值、标出切片边界或引出类型标注。 [↗ 006](006%20脚本启动入口.md)
- `,`　隔开多个参数或元素。单元素元组需要尾逗号。 [↗ 002](002%20函数调用与实参.md)
- `ensure_ascii`　控制 JSON 输出是否把非 ASCII 字符转成转义形式，不改变原始字段含义。 [↗ 073](073%20JSON%20编解码.md)
- `True`　布尔值真，首字母大写。带引号的同名内容是字符串。 [↗ 012](012%20链式比较与边界.md)
- `encode`　按编码把字符串变成字节，接收端需要用相应的解码方式。 [↗ 072](072%20文本编码与读取位置.md)
- `add_header`　给请求补上一个请求头，描述内容类型等信息。 [↗ 079](079%20HTTP%20请求构造与发送.md)
- `print`　把参数转成可读文字输出，默认用空格分隔，末尾换行。屏幕上的字与函数交回的值要分开看。 [↗ 001](001%20源码、解释器与%20print%20输出.md)
- `get_method`　查看请求对象准备使用的 HTTP 方法。 [↗ 079](079%20HTTP%20请求构造与发送.md)
- `len`　取元素个数，字符串按 Unicode 码点计数，字节串按字节计数。 [↗ 010](010%20转义字符与%20repr.md)

</details>

## 独立审查

检查请求正文的真实字节。转义策略会影响传输长度。

[动手实验](../appendix/studio.md) · 008 请求从构造到返回经过哪些站点？

---

[← 第 78 章](078%20URL%20查询参数编码.md)　 /　 [全书目录](../SUMMARY.md)　 /　 [第 80 章 →](080%20HTTP%20状态与响应校验.md)
