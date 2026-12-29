[English](../en/book/147%20Versioned%20handoffs%20between%20agents.md) · [目录](../SUMMARY.md) · [← 146](146%20%E5%90%91%E9%87%8F%E6%A3%80%E7%B4%A2%E4%B8%8E%E8%AF%81%E6%8D%AE%E9%97%A8%E6%A7%9B.md) · [148 →](148%20%E4%BB%8E%E7%8A%B6%E6%80%81%E5%9B%BE%E8%AF%BB%E6%87%82%E6%A1%86%E6%9E%B6%E8%B0%83%E5%BA%A6.md)

第 23 篇 · 接入记忆与协作者 · 147 / 158

# 147　多 Agent 交接与版本冲突

先复习 · [110 多个 Agent 交接时传什么](110%20%E5%A4%9A%20Agent%20%E5%8D%8F%E4%BD%9C%E4%B8%8E%E4%BA%A4%E6%8E%A5.md) · [143 长期记忆的隔离与过期](143%20%E9%95%BF%E6%9C%9F%E8%AE%B0%E5%BF%86%E7%9A%84%E9%9A%94%E7%A6%BB%E4%B8%8E%E8%BF%87%E6%9C%9F.md)

写作助手交来修订，审查助手的意见却基于旧版。两个任务都成功就能合并吗？

## 先预测，再运行

[原例源码](../examples/147.py) · [回放说明](../visualizations/README.md)

```python
current = 2
review = 1
reports = [("T", current, True), ("T", review, True)]
ok = all(task == "T" and rev == current and passed for task, rev, passed in reports)
print("merge" if ok else "review again")
```

## 逐行精读

|行|代码|读法|
|---:|---|---|
|1|`current = 2`|当前草稿版本。|
|2|`review = 1`|审查所见的版本。|
|3|`reports = [("T", current, True), ("T", review, True)]`|收齐两份报告。|
|4|`ok = all(task == "T" and rev == current and passed for task, rev, passed in reports)`|每份都要满足三个条件。|
|5|`print("merge" if ok else "review again")`|拒绝陈旧结论。|

**运行输出**

```text
review again
```

<details><summary>主线程执行行序</summary>

`1 → 2 → 3 → 4 → 4 → 4 → 5`

重复行可能是循环或函数调用。省略库内部事件。

</details>

### 随行复习

- `all`　遇到假就停止并返回假，空输入返回真。 [↗ 013](013%20%E7%9C%9F%E5%80%BC%E4%B8%8E%E7%9F%AD%E8%B7%AF%E6%B1%82%E5%80%BC.md)
- `and`　左侧为假就返回左侧，否则求右侧并返回。结果可能是普通对象。 [↗ 013](013%20%E7%9C%9F%E5%80%BC%E4%B8%8E%E7%9F%AD%E8%B7%AF%E6%B1%82%E5%80%BC.md)
- `==`　比较值是否相等。单个等号才用于赋值或指定参数。 [↗ 012](012%20%E9%93%BE%E5%BC%8F%E6%AF%94%E8%BE%83%E4%B8%8E%E8%BE%B9%E7%95%8C.md)
- `for`　依次取出元素并绑定循环变量，随后执行循环体。推导式也按相同顺序取值。 [↗ 023](023%20for%20%E5%BE%AA%E7%8E%AF%E4%B8%8E%E7%AD%9B%E9%80%89.md)

## 为什么这样写

把任务号、基础版本和结论作为交接契约。合并点核对身份和版本。沿 all 追短路。AI 仅用任务号汇合会复用过期意见。真实存储还需在同一事务里比对和更新。

[回到贯穿项目](../projects/assistant/README.md) · [库与源码阅读](../appendix/toolkit.md)

## 换个条件再读一遍

只把审查版本对齐，哪条条件变了？　[练习文件](../exercises/147.py)

```python
current = 2
review = 2
reports = [("T", current, True), ("T", review, True)]
ok = all(task == "T" and rev == current and passed for task, rev, passed in reports)
print("merge" if ok else "review again")
```

<details><summary>核对改动、输出与答案</summary>

```diff
@@ -2 +2 @@
-review = 1
+review = 2
```

```text
merge
```

第二份报告的版本终于等于当前版本，两份报告的同意标记本来就都是真。

`1 → 2 → 3 → 4 → 4 → 4 → 4 → 5`

|行|代码|读法|
|---:|---|---|
|1|`current = 2`|当前草稿版本。|
|2|`review = 2`|第二份报告的版本终于等于当前版本，两份报告的同意标记本来就都是真。|
|3|`reports = [("T", current, True), ("T", review, True)]`|收齐两份报告。|
|4|`ok = all(task == "T" and rev == current and passed for task, rev, passed in reports)`|每份都要满足三个条件。|
|5|`print("merge" if ok else "review again")`|拒绝陈旧结论。|

- `all`　遇到假就停止并返回假，空输入返回真。 [↗ 013](013%20%E7%9C%9F%E5%80%BC%E4%B8%8E%E7%9F%AD%E8%B7%AF%E6%B1%82%E5%80%BC.md)
- `and`　左侧为假就返回左侧，否则求右侧并返回。结果可能是普通对象。 [↗ 013](013%20%E7%9C%9F%E5%80%BC%E4%B8%8E%E7%9F%AD%E8%B7%AF%E6%B1%82%E5%80%BC.md)
- `==`　比较值是否相等。单个等号才用于赋值或指定参数。 [↗ 012](012%20%E9%93%BE%E5%BC%8F%E6%AF%94%E8%BE%83%E4%B8%8E%E8%BE%B9%E7%95%8C.md)
- `for`　依次取出元素并绑定循环变量，随后执行循环体。推导式也按相同顺序取值。 [↗ 023](023%20for%20%E5%BE%AA%E7%8E%AF%E4%B8%8E%E7%AD%9B%E9%80%89.md)

</details>

## 独立审查

复核所用版本与执行版本分开记录，避免旧结论放行新内容。

[动手实验](../appendix/studio.md) · 073 并行交接时哪个版本会被拒绝？

---

[English](../en/book/147%20Versioned%20handoffs%20between%20agents.md) · [目录](../SUMMARY.md) · [← 146](146%20%E5%90%91%E9%87%8F%E6%A3%80%E7%B4%A2%E4%B8%8E%E8%AF%81%E6%8D%AE%E9%97%A8%E6%A7%9B.md) · [148 →](148%20%E4%BB%8E%E7%8A%B6%E6%80%81%E5%9B%BE%E8%AF%BB%E6%87%82%E6%A1%86%E6%9E%B6%E8%B0%83%E5%BA%A6.md)
