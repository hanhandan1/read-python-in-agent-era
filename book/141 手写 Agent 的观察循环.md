[English](../en/book/141%20Writing%20an%20agent%20observation%20loop.md) · [目录](../SUMMARY.md) · [← 140](140%20%E6%A8%A1%E5%9E%8B%20SDK%20%E7%9A%84%E5%93%8D%E5%BA%94%E9%80%82%E9%85%8D.md) · [142 →](142%20%E6%8F%90%E7%A4%BA%E8%AF%8D%E4%B8%8E%E4%B8%8A%E4%B8%8B%E6%96%87%E5%8F%96%E8%88%8D.md)

第 22 篇 · 从向量到 Agent 决策 · 141 / 158

# 141　手写 Agent 的观察循环

先复习 · [140 模型 SDK 的响应适配](140%20%E6%A8%A1%E5%9E%8B%20SDK%20%E7%9A%84%E5%93%8D%E5%BA%94%E9%80%82%E9%85%8D.md) · [099 Agent 的下一步由谁决定](099%20Agent%20%E5%86%B3%E7%AD%96%E5%BE%AA%E7%8E%AF.md)

让命令行助手先查符号再作答。它如何知道同一个问题已经查过一次？

## 先预测，再运行

[原例源码](../examples/141.py) · [回放说明](../visualizations/README.md)

```python
tools = {"lookup": lambda: "main.py"}
seen = []
for turn in range(2):
    action = "answer" if seen else "lookup"
    if action == "answer":
        print(seen[-1])
        break
    seen.append(tools[action]())
else:
    print("incomplete")
```

## 逐行精读

|行|代码|读法|
|---:|---|---|
|1|`tools = {"lookup": lambda: "main.py"}`|注册无参数只读函数。|
|2|`seen = []`|保存观察值。|
|3|`for turn in range(2):`|最多两次决策。|
|4|`action = "answer" if seen else "lookup"`|用确定性策略代替模型。|
|5|`if action == "answer":`|判断是否已有证据。|
|6|`print(seen[-1])`|交付最新观察。|
|7|`break`|跳过耗尽分支。|
|8|`seen.append(tools[action]())`|查表再调用，保存返回值。|
|9|`else:`|没有 break 才运行。|
|10|`print("incomplete")`|显式标注未完成。|

**运行输出**

```text
main.py
```

<details><summary>主线程执行行序</summary>

`1 → 2 → 3 → 4 → 5 → 8 → 1 → 3 → 4 → 5 → 6 → 7`

重复行可能是循环或函数调用。省略库内部事件。

</details>

### 随行复习

- `for…else`　正常耗尽迭代器时执行 else，遇到 break 则跳过。 [↗ 141](141%20%E6%89%8B%E5%86%99%20Agent%20%E7%9A%84%E8%A7%82%E5%AF%9F%E5%BE%AA%E7%8E%AF.md)
- `range`　生成整数范围，起点包含，终点不含，可指定步长。 [↗ 024](024%20range%20%E4%B8%8E%20enumerate.md)
- `break`　结束最近一层循环，跳过它的 else。 [↗ 026](026%20continue%20%E4%B8%8E%20break.md)
- `lambda`　定义只含一个表达式的匿名函数，表达式的值就是返回值。 [↗ 040](040%20lambda%20%E4%B8%8E%E6%8E%92%E5%BA%8F%E9%94%AE.md)

## 为什么这样写

把策略、工具、观察值分开。策略读列表，宿主通过字典查工具，结果追加进列表，下一轮才可见。沿 for 的 else 看预算耗尽路径。AI 若把最后一次工具输出直接当最终答复，就跳过了检查。

[回到贯穿项目](../projects/assistant/README.md) · [库与源码阅读](../appendix/toolkit.md)

## 换个条件再读一遍

一次机会足够查到符号，为什么仍未完成？　[练习文件](../exercises/141.py)

```python
tools = {"lookup": lambda: "main.py"}
seen = []
for turn in range(1):
    action = "answer" if seen else "lookup"
    if action == "answer":
        print(seen[-1])
        break
    seen.append(tools[action]())
else:
    print("incomplete")
```

<details><summary>核对改动、输出与答案</summary>

```diff
@@ -3 +3 @@
-for turn in range(2):
+for turn in range(1):
```

```text
incomplete
```

第一轮只收集观察值。没有第二轮作答，循环自然结束，执行 else。

`1 → 2 → 3 → 4 → 5 → 8 → 1 → 3 → 10`

|行|代码|读法|
|---:|---|---|
|1|`tools = {"lookup": lambda: "main.py"}`|注册无参数只读函数。|
|2|`seen = []`|保存观察值。|
|3|`for turn in range(1):`|第一轮只收集观察值。没有第二轮作答，循环自然结束，执行 else。|
|4|`action = "answer" if seen else "lookup"`|用确定性策略代替模型。|
|5|`if action == "answer":`|判断是否已有证据。|
|6|`print(seen[-1])`|交付最新观察。|
|7|`break`|跳过耗尽分支。|
|8|`seen.append(tools[action]())`|查表再调用，保存返回值。|
|9|`else:`|没有 break 才运行。|
|10|`print("incomplete")`|显式标注未完成。|

- `for…else`　正常耗尽迭代器时执行 else，遇到 break 则跳过。 [↗ 141](141%20%E6%89%8B%E5%86%99%20Agent%20%E7%9A%84%E8%A7%82%E5%AF%9F%E5%BE%AA%E7%8E%AF.md)
- `range`　生成整数范围，起点包含，终点不含，可指定步长。 [↗ 024](024%20range%20%E4%B8%8E%20enumerate.md)
- `break`　结束最近一层循环，跳过它的 else。 [↗ 026](026%20continue%20%E4%B8%8E%20break.md)
- `lambda`　定义只含一个表达式的匿名函数，表达式的值就是返回值。 [↗ 040](040%20lambda%20%E4%B8%8E%E6%8E%92%E5%BA%8F%E9%94%AE.md)

</details>

## 独立审查

观察事件已有结果却没有最终答复。测试轮次耗尽后的状态。

[动手实验](../appendix/studio.md) · 107 观察结果如何改变下一次决策？

---

[English](../en/book/141%20Writing%20an%20agent%20observation%20loop.md) · [目录](../SUMMARY.md) · [← 140](140%20%E6%A8%A1%E5%9E%8B%20SDK%20%E7%9A%84%E5%93%8D%E5%BA%94%E9%80%82%E9%85%8D.md) · [142 →](142%20%E6%8F%90%E7%A4%BA%E8%AF%8D%E4%B8%8E%E4%B8%8A%E4%B8%8B%E6%96%87%E5%8F%96%E8%88%8D.md)
