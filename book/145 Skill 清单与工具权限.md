[English](../en/book/145%20Skill%20manifests%20and%20capabilities.md) · [目录](../SUMMARY.md) · [← 144](144%20MCP%20%E5%AE%A2%E6%88%B7%E7%AB%AF%E4%B8%8E%E6%9C%8D%E5%8A%A1%E7%AB%AF%E5%88%86%E5%B7%A5.md) · [146 →](146%20%E5%90%91%E9%87%8F%E6%A3%80%E7%B4%A2%E4%B8%8E%E8%AF%81%E6%8D%AE%E9%97%A8%E6%A7%9B.md)

第 23 篇 · 接入记忆与协作者 · 145 / 158

# 145　Skill 清单与工具权限

先复习 · [133 inspect 与调用签名](133%20inspect%20%E4%B8%8E%E8%B0%83%E7%94%A8%E7%AD%BE%E5%90%8D.md) · [144 MCP 客户端与服务端分工](144%20MCP%20%E5%AE%A2%E6%88%B7%E7%AB%AF%E4%B8%8E%E6%9C%8D%E5%8A%A1%E7%AB%AF%E5%88%86%E5%B7%A5.md)

一个审查 Skill 说自己需要读取和写入。谁有权授予写入能力？

## 先预测，再运行

[原例源码](../examples/145.py) · [回放说明](../visualizations/README.md)

```python
manifest = {"name": "review", "needs": {"read", "write"}}
granted = {"read"}
missing = manifest["needs"] - granted
print(sorted(missing) if missing else "ready")
```

## 逐行精读

|行|代码|读法|
|---:|---|---|
|1|`manifest = {"name": "review", "needs": {"read", "write"}}`|声明任务所需能力。|
|2|`granted = {"read"}`|权限来自宿主。|
|3|`missing = manifest["needs"] - granted`|计算尚未获准的能力。|
|4|`print(sorted(missing) if missing else "ready")`|失败时列出缺项。|

**运行输出**

```text
['write']
```

<details><summary>主线程执行行序</summary>

`1 → 2 → 3 → 4`

重复行可能是循环或函数调用。省略库内部事件。

</details>

### 随行复习

- `集合差集`　从左侧所需能力中去掉右侧已批准能力，留下缺少的授权。 [↗ 145](145%20Skill%20%E6%B8%85%E5%8D%95%E4%B8%8E%E5%B7%A5%E5%85%B7%E6%9D%83%E9%99%90.md)
- `set`　构造不重复元素的集合，不能依靠遍历顺序。 [↗ 020](020%20%E9%9B%86%E5%90%88%E5%8E%BB%E9%87%8D%E4%B8%8E%E5%B7%AE%E9%9B%86.md)
- `sorted`　按规则生成排序后的新列表，输入本身不会被原地排序。 [↗ 017](017%20%E5%88%97%E8%A1%A8%E7%9A%84%E5%8E%9F%E5%9C%B0%E4%BF%AE%E6%94%B9.md)
- `if`　条件成立时才执行分支。在推导式中还能筛选元素。 [↗ 022](022%20%E6%9D%A1%E4%BB%B6%E5%88%86%E6%94%AF.md)

## 为什么这样写

Skill 描述工作步骤，插件实现工具，宿主依据可信配置决定能否运行。沿集合差集找出未授权项。AI 若把清单里的要求直接并入权限集合，文档就变成授权者。

[回到贯穿项目](../projects/assistant/README.md) · [库与源码阅读](../appendix/toolkit.md)

## 换个条件再读一遍

删去写入需求后能启动吗？　[练习文件](../exercises/145.py)

```python
manifest = {"name": "review", "needs": {"read"}}
granted = {"read"}
missing = manifest["needs"] - granted
print(sorted(missing) if missing else "ready")
```

<details><summary>核对改动、输出与答案</summary>

```diff
@@ -1 +1 @@
-manifest = {"name": "review", "needs": {"read", "write"}}
+manifest = {"name": "review", "needs": {"read"}}
```

```text
ready
```

所需能力全部得到满足，差集为空。启动后每次调用仍需验证具体路径与参数。

`1 → 2 → 3 → 4`

|行|代码|读法|
|---:|---|---|
|1|`manifest = {"name": "review", "needs": {"read"}}`|所需能力全部得到满足，差集为空。启动后每次调用仍需验证具体路径与参数。|
|2|`granted = {"read"}`|权限来自宿主。|
|3|`missing = manifest["needs"] - granted`|计算尚未获准的能力。|
|4|`print(sorted(missing) if missing else "ready")`|失败时列出缺项。|

- `集合差集`　从左侧所需能力中去掉右侧已批准能力，留下缺少的授权。 [↗ 145](145%20Skill%20%E6%B8%85%E5%8D%95%E4%B8%8E%E5%B7%A5%E5%85%B7%E6%9D%83%E9%99%90.md)
- `set`　构造不重复元素的集合，不能依靠遍历顺序。 [↗ 020](020%20%E9%9B%86%E5%90%88%E5%8E%BB%E9%87%8D%E4%B8%8E%E5%B7%AE%E9%9B%86.md)
- `sorted`　按规则生成排序后的新列表，输入本身不会被原地排序。 [↗ 017](017%20%E5%88%97%E8%A1%A8%E7%9A%84%E5%8E%9F%E5%9C%B0%E4%BF%AE%E6%94%B9.md)
- `if`　条件成立时才执行分支。在推导式中还能筛选元素。 [↗ 022](022%20%E6%9D%A1%E4%BB%B6%E5%88%86%E6%94%AF.md)

</details>

## 独立审查

必要权限不足时拒绝启动。删去多余能力后复测最小可用集合。

[动手实验](../appendix/studio.md) · 108 清单允许了哪些工具？

---

[English](../en/book/145%20Skill%20manifests%20and%20capabilities.md) · [目录](../SUMMARY.md) · [← 144](144%20MCP%20%E5%AE%A2%E6%88%B7%E7%AB%AF%E4%B8%8E%E6%9C%8D%E5%8A%A1%E7%AB%AF%E5%88%86%E5%B7%A5.md) · [146 →](146%20%E5%90%91%E9%87%8F%E6%A3%80%E7%B4%A2%E4%B8%8E%E8%AF%81%E6%8D%AE%E9%97%A8%E6%A7%9B.md)
