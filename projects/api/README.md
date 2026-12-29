# 一条 API 的内存往返

[项目列表](../README.md)　 /　 [无注释源码](main.py)

用一对输入输出模拟后端接口。先追方法和路径，再看状态码和响应正文。这里没有套接字，传输层、用户身份和数据库都省略了。


```powershell
python projects/api/main.py
```


## 通读


```python
import json
catalog = {7: "山", 9: "海"}
def handle(method, path):
    parts = path.split("/")
    if len(parts) != 3 or parts[:2] != ["", "books"]:
        return 404, {"error": "路径未知"}
    if method != "GET":
        return 405, {"error": "方法不支持"}
    raw = parts[2]
    if not (raw.isascii() and raw.isdecimal() and len(raw) <= 6):
        return 400, {"error": "编号格式"}
    key = int(raw)
    if key not in catalog:
        return 404, {"error": "没有这本书"}
    return 200, {"title": catalog[key]}
for method, path in [("GET", "/books/7"), ("GET", "/books/a"), ("POST", "/books/7"), ("GET", "/books/8")]:
    status, body = handle(method, path)
    print(status, json.dumps(body, ensure_ascii=False))
```


## 逐行定位

| 行 | 语句 | 为什么写在这里 |
|---:|---|---|
|1|`import json`|JSON 让响应体具有约定的结构。|
|2|`catalog = {7: "山", 9: "海"}`|用整数编号查名字，避免把字符串键和整数键混用。|
|3|`def handle(method, path):`|函数接收两个字符串，交回状态与响应对象。|
|4|`parts = path.split("/")`|路径开头的斜线会得到一个空的首段。|
|5|`if len(parts) != 3 or parts[:2] != ["", "books"]:`|先检查路由形状，未匹配就提前退出。|
|6|`return 404, {"error": "路径未知"}`|逗号把状态和字典组成元组。|
|7|`if method != "GET":`|路由存在，但当前只支持读取。|
|8|`return 405, {"error": "方法不支持"}`|调用者据此检查请求方式。|
|9|`raw = parts[2]`|经过长度检查后，第三段才可以安全访问。|
|10|`if not (raw.isascii() and raw.isdecimal() and len(raw) <= 6):`|限定为一到六位 ASCII 数字，空串也无法通过。|
|11|`return 400, {"error": "编号格式"}`|明确格式错误，区别于查不到记录。|
|12|`key = int(raw)`|把合法的路径片段转换成目录的键类型。|
|13|`if key not in catalog:`|这里的 in 查的是键。|
|14|`return 404, {"error": "没有这本书"}`|合法编号也可能没有对应的书。|
|15|`return 200, {"title": catalog[key]}`|查到后才取值。|
|16|`for method, path in [("GET", "/books/7"), ("GET", "/books/a"), ("POST", "/books/7"), ("GET", "/books/8")]:`|一轮检查成功与三种失败。|
|17|`status, body = handle(method, path)`|二元组按位置解包给两个变量。|
|18|`print(status, json.dumps(body, ensure_ascii=False))`|序列化时保留中文，便于在终端观察。|

## 运行结果


```text
200 {"title": "山"}
400 {"error": "编号格式"}
405 {"error": "方法不支持"}
404 {"error": "没有这本书"}
```


## 旧知识回顾

- `import`　加载模块并绑定名字，导入时可能运行模块顶层代码。 [↗ 005](../../book/005.md)
- `=`　在赋值语句中先算右边，再把结果交给左边。参数表里还可指定默认值或按名称传参。 [↗ 003](../../book/003.md)
- `{}`　空花括号建字典，有键值对时也建字典。只列元素则建集合。 [↗ 019](../../book/019.md)
- `数字`　不带引号的数值字面量。整数可以精确计数，带小数点的通常是浮点近似值。 [↗ 001](../../book/001.md)
- `:`　可引出缩进块，也可分开字典键值、标出切片边界或引出类型标注。 [↗ 006](../../book/006.md)
- `引号`　标出字符串的边界。外层引号本身通常不属于内容，空字符串长度为零。 [↗ 001](../../book/001.md)
- `,`　隔开多个参数或元素。单元素元组需要尾逗号。 [↗ 002](../../book/002.md)
- `def`　建立函数并绑定名字。普通函数体等调用时才执行。 [↗ 029](../../book/029.md)
- `()`　紧跟可调用对象，表示调用，里面是实参。也能给表达式分组、写元组，或列出函数形参。 [↗ 001](../../book/001.md)
- `缩进`　同层语句对齐。冒号后的缩进块归上层控制，退回一层表示结束。 [↗ 006](../../book/006.md)
- `.`　按名称取得属性或方法。方法后跟括号才会发起调用。 [↗ 005](../../book/005.md)
- `split`　按分隔符拆成列表，省略分隔符时按连续空白切分。 [↗ 016](../../book/016.md)
- `if`　条件成立时才执行分支。在推导式中还能筛选元素。 [↗ 022](../../book/022.md)
- `len`　取元素个数，字符串按 Unicode 码点计数，字节串按字节计数。 [↗ 010](../../book/010.md)
- `!=`　判断两个值是否不同。 [↗ 012](../../book/012.md)
- `or`　左侧为真就返回左侧，否则求右侧并返回。零和空容器也会触发后备值。 [↗ 013](../../book/013.md)
- `[]`　单独用能建列表，跟在对象后取元素或切片，类型标注里用来补充元素等类型。 [↗ 015](../../book/015.md)
- `return`　结束当前函数并交回结果。省略结果时返回 None。 [↗ 029](../../book/029.md)
- `not`　取反真值。与 in、is 连用时否定对应的测试。 [↗ 013](../../book/013.md)
- `and`　左侧为假就返回左侧，否则求右侧并返回。结果可能是普通对象。 [↗ 013](../../book/013.md)
- `<=`　小于或等于，边界值包含在内。 [↗ 012](../../book/012.md)
- `int`　把合适的数字或整数字符串转成整数，浮点转整数朝零截断。 [↗ 004](../../book/004.md)
- `in`　在条件中检测成员，字典默认检查键。跟在 for 后面时标出遍历来源。 [↗ 019](../../book/019.md)
- `for`　依次取出元素并绑定循环变量，随后执行循环体。推导式也按相同顺序取值。 [↗ 023](../../book/023.md)
- `print`　把参数转成可读文字输出，默认用空格分隔，末尾换行。屏幕上的字与函数交回的值要分开看。 [↗ 001](../../book/001.md)
- `dumps`　将对象序列化。json 生成文本，pickle 生成二进制数据。 [↗ 073](../../book/073.md)
- `ensure_ascii`　控制 JSON 输出是否把非 ASCII 字符转成转义形式，不改变原始字段含义。 [↗ 073](../../book/073.md)
- `False`　布尔值假。字符串 "False" 有内容，放进条件里反而是真。 [↗ 012](../../book/012.md)

## 想一想

请求 /books/007 能查到山吗？

<details><summary>核对思路</summary>

可以。转换为整数后得到 7。如果编号是固定宽度的字符串，就必须改用字符串键，还要定义前导零是否有效。

</details>
