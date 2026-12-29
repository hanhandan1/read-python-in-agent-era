[English](../en/book/071%20Reading%20path%20components%20with%20pathlib.md) · [← 第 70 章](070%20模块缓存.md)　 /　 [全书目录](../SUMMARY.md)　 /　 [第 72 章 →](072%20文本编码与读取位置.md)

第 11 篇　文件、文本与标准库　 ·　全书 71 / 158

# 071　用 pathlib 看清路径的最后几段

先复习 · [016 把一行配置拆开，再拼成另一种格式](016%20%E5%AD%97%E7%AC%A6%E4%B8%B2%E6%8B%86%E5%88%86%E4%B8%8E%E6%8B%BC%E6%8E%A5.md) · [064 import 之后，当前文件里多了哪个名字？](064%20%E5%AF%BC%E5%85%A5%E4%B8%8E%E5%88%AB%E5%90%8D.md)

> 追一条记录从路径到字节，再到 Python 对象的旅程。

**本篇路线**

```mermaid
flowchart LR
    N0["定位路径"] --> N1["读取字节"] --> N2["按编码解码"] --> N3["解析结构"] --> N4["统计结果"]
```


导出功能把文件保存到了 report.tar.md，需求却是 report.md。追踪路径时，先确认用什么规则拆分文件名。pathlib 提供路径对象，可以分别取得文件名、所在目录、最后一段后缀和去掉最后一段后缀的名称。PurePosixPath 只按约定的斜杠语法处理路径，不会访问真实磁盘，适合在不同操作系统上重现同一份路径示例。这里每次构造都会得到新路径。

## 先读一遍，猜猜会发生什么

[原例源码](../examples/071.py) · [离线单步回放说明](../visualizations/README.md)


```python
from pathlib import PurePosixPath
root = PurePosixPath("notes")
path = root / "report.tar.gz"
print(path.parent, path.name)
print(path.stem, path.suffixes)
print(path.with_suffix(".md"))
```


## 逐行精读

| 行 | 读到的代码 | 这一行在做什么 |
| ---: | --- | --- |
| 1 | `from pathlib import PurePosixPath` | 选择固定路径语法，让各平台看到相同结果 |
| 2 | `root = PurePosixPath("notes")` | 构造相对路径对象，不执行目录创建 |
| 3 | `path = root / "report.tar.gz"` | 斜杠在路径对象上表示拼接路径片段 |
| 4 | `print(path.parent, path.name)` | 分离所在目录和完整文件名 |
| 5 | `print(path.stem, path.suffixes)` | 比较去掉最后后缀的名称和全部后缀列表 |
| 6 | `print(path.with_suffix(".md"))` | 返回只替换最后一个后缀的新路径 |

**运行输出**

```text
notes report.tar.gz
report.tar ['.tar', '.gz']
notes/report.tar.md
```


<details><summary>对照执行顺序 · 数字代表行号</summary>

`1 → 2 → 3 → 4 → 5 → 6`

记录的是主线程在这份源码中触发的 Python 行事件。重复行可能来自循环、函数调用或一次表达式里的多次求值。库内部和其他线程没有列在这里。

</details>

### 这一段用到的知识

- `from`　指明从哪个模块取名字。跟在 yield 后表示委托迭代，跟在 raise 后表示异常来源。 [↗ 005](005%20import%20与标准库.md)
- `import`　加载模块并绑定名字，导入时可能运行模块顶层代码。 [↗ 005](005%20import%20与标准库.md)
- `PurePosixPath`　按正斜线分隔的规则拆解和拼接路径，无须实际访问磁盘。 [↗ 071](071%20pathlib%20路径解析.md)
- `=`　在赋值语句中先算右边，再把结果交给左边。参数表里还可指定默认值或按名称传参。 [↗ 003](003%20赋值与变量绑定.md)
- `()`　紧跟可调用对象，表示调用，里面是实参。也能给表达式分组、写元组，或列出函数形参。 [↗ 001](001%20源码、解释器与%20print%20输出.md)
- `引号`　标出字符串的边界。外层引号本身通常不属于内容，空字符串长度为零。 [↗ 001](001%20源码、解释器与%20print%20输出.md)
- `/`　普通除法，两个整数相除也会得到浮点数。 [↗ 008](008%20除法、整除与取余.md)
- `print`　把参数转成可读文字输出，默认用空格分隔，末尾换行。屏幕上的字与函数交回的值要分开看。 [↗ 001](001%20源码、解释器与%20print%20输出.md)
- `.`　按名称取得属性或方法。方法后跟括号才会发起调用。 [↗ 005](005%20import%20与标准库.md)
- `parent`　路径上一级的逻辑路径，根路径的上一级仍然是根。 [↗ 071](071%20pathlib%20路径解析.md)
- `,`　隔开多个参数或元素。单元素元组需要尾逗号。 [↗ 002](002%20函数调用与实参.md)
- `stem`　路径最后一段去掉最末扩展名后剩下的部分。 [↗ 071](071%20pathlib%20路径解析.md)
- `suffixes`　返回文件名末尾一串扩展名组成的列表。 [↗ 071](071%20pathlib%20路径解析.md)
- `with_suffix`　返回更换最后一个扩展名的新路径，不会修改磁盘上的文件。 [↗ 071](071%20pathlib%20路径解析.md)

## 为什么这样写

如果业务只改扩展名，with_suffix 比手动拼字符串更易读。遇到多段后缀则应先约定要去掉几段。操作真实本地文件一般用 Path，创建路径对象本身不会创建文件。还要区分路径表示和文件内容，改名字无法把压缩数据转换成真正的文档。

**顺手复习**　[001 第一行代码到底由谁来读](001%20源码、解释器与%20print%20输出.md) · [008 分批任务为什么会漏掉最后一批](008%20除法、整除与取余.md) · [002 读懂一对括号里的请求](002%20函数调用与实参.md)

## 换个条件再读一遍

先移除一次后缀，再替换一次，为什么目录不变，文件名却少了一段？　[打开练习文件](../exercises/071.py)


```python
from pathlib import PurePosixPath
root = PurePosixPath("notes")
path = root / "report.tar.gz"
print(path.parent, path.name)
print(path.stem, path.suffixes)
print(path.with_suffix("").with_suffix(".md"))
```


<details><summary>先预测，再展开看改动、输出和解析</summary>

下面减号表示拿掉的旧行，加号表示加入的新行。


```diff
-print(path.with_suffix(".md"))
+print(path.with_suffix("").with_suffix(".md"))
```


**运行输出**

```text
notes report.tar.gz
report.tar ['.tar', '.gz']
notes/report.md
```


最后得到 notes/report.md。第一次把 .gz 去掉，第二次将剩下的 .tar 换为 .md。两次都只返回文件名最后部分发生变化的新路径，原目录保持不变。

改动版的实际行序为 `1 → 2 → 3 → 4 → 5 → 6`。

**逐行核对改动版**

- 第 1 行　接着执行第 2 行。　PurePosixPath → 类 PurePosixPath
- 第 2 行　接着执行第 3 行。　root → &lt;PurePosixPath>
- 第 3 行　接着执行第 4 行。　path → &lt;PurePosixPath>
- 第 4 行　接着执行第 5 行。　输出 'notes report.tar.gz\n'
- 第 5 行　接着执行第 6 行。　输出 "report.tar ['.tar', '.gz']\n"
- 第 6 行　改动行。随后结束。　输出 'notes/report.md'

**再认一遍这里的知识点**

- `from`　指明从哪个模块取名字。跟在 yield 后表示委托迭代，跟在 raise 后表示异常来源。 [↗ 005](005%20import%20与标准库.md)
- `import`　加载模块并绑定名字，导入时可能运行模块顶层代码。 [↗ 005](005%20import%20与标准库.md)
- `PurePosixPath`　按正斜线分隔的规则拆解和拼接路径，无须实际访问磁盘。 [↗ 071](071%20pathlib%20路径解析.md)
- `=`　在赋值语句中先算右边，再把结果交给左边。参数表里还可指定默认值或按名称传参。 [↗ 003](003%20赋值与变量绑定.md)
- `()`　紧跟可调用对象，表示调用，里面是实参。也能给表达式分组、写元组，或列出函数形参。 [↗ 001](001%20源码、解释器与%20print%20输出.md)
- `引号`　标出字符串的边界。外层引号本身通常不属于内容，空字符串长度为零。 [↗ 001](001%20源码、解释器与%20print%20输出.md)
- `/`　普通除法，两个整数相除也会得到浮点数。 [↗ 008](008%20除法、整除与取余.md)
- `print`　把参数转成可读文字输出，默认用空格分隔，末尾换行。屏幕上的字与函数交回的值要分开看。 [↗ 001](001%20源码、解释器与%20print%20输出.md)
- `.`　按名称取得属性或方法。方法后跟括号才会发起调用。 [↗ 005](005%20import%20与标准库.md)
- `parent`　路径上一级的逻辑路径，根路径的上一级仍然是根。 [↗ 071](071%20pathlib%20路径解析.md)
- `,`　隔开多个参数或元素。单元素元组需要尾逗号。 [↗ 002](002%20函数调用与实参.md)
- `stem`　路径最后一段去掉最末扩展名后剩下的部分。 [↗ 071](071%20pathlib%20路径解析.md)
- `suffixes`　返回文件名末尾一串扩展名组成的列表。 [↗ 071](071%20pathlib%20路径解析.md)
- `with_suffix`　返回更换最后一个扩展名的新路径，不会修改磁盘上的文件。 [↗ 071](071%20pathlib%20路径解析.md)

</details>

## 独立审查

为双后缀归档生成新名，确认只移除了预期的后缀。

[动手实验](../appendix/studio.md) · 在本章展开调用栈与变量动画。

---

[← 第 70 章](070%20模块缓存.md)　 /　 [全书目录](../SUMMARY.md)　 /　 [第 72 章 →](072%20文本编码与读取位置.md)
