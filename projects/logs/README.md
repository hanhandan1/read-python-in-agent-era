# 日志分析器

[项目列表](../README.md)　 /　 [无注释源码](main.py)

为什么显示了三条失败，实际却只有两个任务失败？一次任务可能重试，日志行数与任务数描述的是两件事。把每条记录当作一次事件，再按任务号聚合。


```powershell
python projects/logs/main.py
```


## 通读


```python
import json
from collections import Counter
raw = ['{"id":"A","ok":false}', '{"id":"A","ok":false}', '损坏', '{"id":"B","ok":false}', '{}']
failures = Counter()
invalid = 0
for line in raw:
    try:
        data = json.loads(line)
    except json.JSONDecodeError:
        invalid += 1
        continue
    if not isinstance(data, dict) or not isinstance(data.get("id"), str) or not data["id"].strip() or type(data.get("ok")) is not bool:
        invalid += 1
        continue
    if not data["ok"]:
        failures[data["id"]] += 1
print("失败事件", failures.total(), "涉及任务", len(failures), "异常记录", invalid)
```


## 逐行定位

| 行 | 语句 | 为什么写在这里 |
|---:|---|---|
|1|`import json`|取标准库的结构化文本解析工具，不直接按逗号切分。|
|2|`from collections import Counter`|Counter 既能按键计数，又能计算总次数。|
|3|`raw = ['{"id":"A","ok":false}', '{"id":"A","ok":false}', '损坏', '{"id":"B","ok":false}', '{}']`|五条固定记录模拟日志文件，真假按 JSON 的小写拼法写。|
|4|`failures = Counter()`|新建计数器，尚未计数的键按零处理。|
|5|`invalid = 0`|单独保存坏记录数，不能把坏记录算作正常。|
|6|`for line in raw:`|每次只处理一条，某条损坏仍然保留其他统计。|
|7|`try:`|限定异常边界，只负责处理解析失败。|
|8|`data = json.loads(line)`|把单行文字还原为 Python 对象。|
|9|`except json.JSONDecodeError:`|只有 JSON 语法错误走这里，便于发现其他代码错误。|
|10|`invalid += 1`|整数加一，再把新值写回。|
|11|`continue`|跳过本条的业务判断，取下一行。|
|12|`if not isinstance(data, dict) or not isinstance(data.get("id"), str) or not data["id"].strip() or type(data.get("ok")) is not bool:`|用 or 短路挡住非字典、空编号、缺键和非布尔状态。|
|13|`invalid += 1`|语法对但字段不合法也要记录。|
|14|`continue`|避免无效数据进入统计。|
|15|`if not data["ok"]:`|布尔假代表这次执行明确失败。|
|16|`failures[data["id"]] += 1`|相同编号的多次失败落在同一个键。|
|17|`print("失败事件", failures.total(), "涉及任务", len(failures), "异常记录", invalid)`|total 累加所有次数，len 数有多少个不同的键。|

## 运行结果


```text
失败事件 3 涉及任务 2 异常记录 2
```


## 旧知识回顾

- `import`　加载模块并绑定名字，导入时可能运行模块顶层代码。 [↗ 005](../../book/005.md)
- `from`　指明从哪个模块取名字。跟在 yield 后表示委托迭代，跟在 raise 后表示异常来源。 [↗ 005](../../book/005.md)
- `Counter`　把可哈希元素及其次数记在一起，按键索引一个缺失元素通常得到零。 [↗ 077](../../book/077.md)
- `=`　在赋值语句中先算右边，再把结果交给左边。参数表里还可指定默认值或按名称传参。 [↗ 003](../../book/003.md)
- `[]`　单独用能建列表，跟在对象后取元素或切片，类型标注里用来补充元素等类型。 [↗ 015](../../book/015.md)
- `引号`　标出字符串的边界。外层引号本身通常不属于内容，空字符串长度为零。 [↗ 001](../../book/001.md)
- `,`　隔开多个参数或元素。单元素元组需要尾逗号。 [↗ 002](../../book/002.md)
- `()`　紧跟可调用对象，表示调用，里面是实参。也能给表达式分组、写元组，或列出函数形参。 [↗ 001](../../book/001.md)
- `数字`　不带引号的数值字面量。整数可以精确计数，带小数点的通常是浮点近似值。 [↗ 001](../../book/001.md)
- `for`　依次取出元素并绑定循环变量，随后执行循环体。推导式也按相同顺序取值。 [↗ 023](../../book/023.md)
- `in`　在条件中检测成员，字典默认检查键。跟在 for 后面时标出遍历来源。 [↗ 019](../../book/019.md)
- `:`　可引出缩进块，也可分开字典键值、标出切片边界或引出类型标注。 [↗ 006](../../book/006.md)
- `缩进`　同层语句对齐。冒号后的缩进块归上层控制，退回一层表示结束。 [↗ 006](../../book/006.md)
- `try`　划出可能失败的代码，异常发生后跳过该块剩余语句。 [↗ 027](../../book/027.md)
- `.`　按名称取得属性或方法。方法后跟括号才会发起调用。 [↗ 005](../../book/005.md)
- `loads`　反序列化。json 解析结构化数据，pickle 只能用于可信来源。 [↗ 073](../../book/073.md)
- `except`　按异常类型匹配，找到合适的分支才接手处理。 [↗ 027](../../book/027.md)
- `+=`　用原值参加运算，再写回。可变对象可能就地改变，别名也能看见。 [↗ 025](../../book/025.md)
- `continue`　跳过本轮余下部分，进入下一轮判断或取值。 [↗ 026](../../book/026.md)
- `if`　条件成立时才执行分支。在推导式中还能筛选元素。 [↗ 022](../../book/022.md)
- `not`　取反真值。与 in、is 连用时否定对应的测试。 [↗ 013](../../book/013.md)
- `isinstance`　检查对象是否属于指定类或其子类。 [↗ 047](../../book/047.md)
- `dict`　用键值对建映射，重复键保留最后写入的值。 [↗ 019](../../book/019.md)
- `or`　左侧为真就返回左侧，否则求右侧并返回。零和空容器也会触发后备值。 [↗ 013](../../book/013.md)
- `get`　字典按键取值，缺键才使用默认值，未给默认值时返回 None。键存在且值为 None 时仍返回 None。 [↗ 019](../../book/019.md)
- `str`　文本类型。调用 str 会得到对象的文字表示。 [↗ 004](../../book/004.md)
- `strip`　去掉两端指定字符，省略时移除两端空白，不改中间内容。 [↗ 016](../../book/016.md)
- `type`　单参数调用时取得实际类型。查看类型能解释为什么同一运算行为不同。 [↗ 004](../../book/004.md)
- `is`　比较是否指向同一个对象。判断缺值常写 is None。 [↗ 014](../../book/014.md)
- `bool`　把对象按真值规则转换成 True 或 False。 [↗ 012](../../book/012.md)
- `print`　把参数转成可读文字输出，默认用空格分隔，末尾换行。屏幕上的字与函数交回的值要分开看。 [↗ 001](../../book/001.md)
- `len`　取元素个数，字符串按 Unicode 码点计数，字节串按字节计数。 [↗ 010](../../book/010.md)

## 想一想

如果要统计最后一次仍然失败的任务，应当在哪一步改？

<details><summary>核对思路</summary>

按已确认的时间顺序覆盖每个编号的最后状态，然后统计状态为假的编号。当前算法无法区分已恢复和始终失败。

</details>
