[English](../en/book/133%20Binding%20tool%20arguments%20with%20inspect.md) · [目录](../SUMMARY.md) · [← 132](132%20%E9%97%AD%E5%8C%85%E4%B8%8E%E5%AD%97%E8%8A%82%E7%A0%81%E5%8F%96%E5%80%BC.md) · [134 →](134%20%E8%99%9A%E6%8B%9F%E7%8E%AF%E5%A2%83%E4%B8%8E%E4%BE%9D%E8%B5%96%E7%BA%A6%E6%9D%9F.md)

第 20 篇 · 从数据结构到可替换组件 · 133 / 158

# 133　inspect 与调用签名

先复习 · [039 读懂工具调用里的星号和双星号](039%20%E5%8F%AF%E5%8F%98%E5%8F%82%E6%95%B0%E4%B8%8E%E5%8F%82%E6%95%B0%E8%A7%A3%E5%8C%85.md) · [057 冒号和箭头到底保证了什么？](057%20%E7%B1%BB%E5%9E%8B%E6%8F%90%E7%A4%BA.md)

文档说工具接受路径和行号。能否在打开文件前找出拼错的参数？

## 先预测，再运行

[原例源码](../examples/133.py) · [回放说明](../visualizations/README.md)

```python
import inspect
def show(path, *, line=1):
    return path, line
args = {"line": 3}
try:
    bound = inspect.signature(show).bind("demo.py", **args)
    bound.apply_defaults()
    print(bound.arguments)
except TypeError:
    print("invalid")
```

## 逐行精读

|行|代码|读法|
|---:|---|---|
|1|`import inspect`|载入自省模块。|
|2|`def show(path, *, line=1):`|星号后必须按名传值。|
|3|`return path, line`|本例不会进入这个函数体。|
|4|`args = {"line": 3}`|模拟模型提议。|
|5|`try:`|只处理绑定问题。|
|6|`bound = inspect.signature(show).bind("demo.py", **args)`|把字段展开后与签名匹配。|
|7|`bound.apply_defaults()`|补入省略的默认参数。|
|8|`print(bound.arguments)`|查看形参名到值的映射。|
|9|`except TypeError:`|捕获签名不符。|
|10|`print("invalid")`|在调用之前停止。|

**运行输出**

```text
{'path': 'demo.py', 'line': 3}
```

<details><summary>主线程执行行序</summary>

`1 → 2 → 4 → 5 → 6 → 7 → 8`

重复行可能是循环或函数调用。省略库内部事件。

</details>

### 随行复习

- `Signature.bind`　按函数的调用规则绑定实参，返回 BoundArguments，不运行函数体。 [↗ 133](133%20inspect%20%E4%B8%8E%E8%B0%83%E7%94%A8%E7%AD%BE%E5%90%8D.md)
- `**`　数值运算时求幂，在调用中可将映射展开成关键字参数。 [↗ 008](008%20%E9%99%A4%E6%B3%95%E3%80%81%E6%95%B4%E9%99%A4%E4%B8%8E%E5%8F%96%E4%BD%99.md)
- `TypeError`　对象类型或调用形式与操作不匹配。 [↗ 027](027%20%E5%BC%82%E5%B8%B8%E6%8D%95%E8%8E%B7%E4%B8%8E%E5%88%86%E6%94%AF.md)
- `try`　划出可能失败的代码，异常发生后跳过该块剩余语句。 [↗ 027](027%20%E5%BC%82%E5%B8%B8%E6%8D%95%E8%8E%B7%E4%B8%8E%E5%88%86%E6%94%AF.md)

## 为什么这样写

inspect.signature 构造签名，Signature.bind 沿参数种类匹配实参。成功交回 BoundArguments。它不执行函数，也不验证标注类型。AI 仅靠绑定放行参数时，还要补路径范围与正整数检查。

[回到贯穿项目](../projects/assistant/README.md) · [库与源码阅读](../appendix/toolkit.md)

## 换个条件再读一遍

传入错误键会自动回到默认值吗？　[练习文件](../exercises/133.py)

```python
import inspect
def show(path, *, line=1):
    return path, line
args = {"lines": 3}
try:
    bound = inspect.signature(show).bind("demo.py", **args)
    bound.apply_defaults()
    print(bound.arguments)
except TypeError:
    print("invalid")
```

<details><summary>核对改动、输出与答案</summary>

```diff
@@ -4 +4 @@
-args = {"line": 3}
+args = {"lines": 3}
```

```text
invalid
```

不认识的关键字触发 TypeError。只有省略 line 且没有多余字段时，apply_defaults 才会补一。

`1 → 2 → 4 → 5 → 6 → 9 → 10`

|行|代码|读法|
|---:|---|---|
|1|`import inspect`|载入自省模块。|
|2|`def show(path, *, line=1):`|星号后必须按名传值。|
|3|`return path, line`|本例不会进入这个函数体。|
|4|`args = {"lines": 3}`|不认识的关键字触发 TypeError。只有省略 line 且没有多余字段时，apply_defaults 才会补一。|
|5|`try:`|只处理绑定问题。|
|6|`bound = inspect.signature(show).bind("demo.py", **args)`|把字段展开后与签名匹配。|
|7|`bound.apply_defaults()`|补入省略的默认参数。|
|8|`print(bound.arguments)`|查看形参名到值的映射。|
|9|`except TypeError:`|捕获签名不符。|
|10|`print("invalid")`|在调用之前停止。|

- `Signature.bind`　按函数的调用规则绑定实参，返回 BoundArguments，不运行函数体。 [↗ 133](133%20inspect%20%E4%B8%8E%E8%B0%83%E7%94%A8%E7%AD%BE%E5%90%8D.md)
- `**`　数值运算时求幂，在调用中可将映射展开成关键字参数。 [↗ 008](008%20%E9%99%A4%E6%B3%95%E3%80%81%E6%95%B4%E9%99%A4%E4%B8%8E%E5%8F%96%E4%BD%99.md)
- `TypeError`　对象类型或调用形式与操作不匹配。 [↗ 027](027%20%E5%BC%82%E5%B8%B8%E6%8D%95%E8%8E%B7%E4%B8%8E%E5%88%86%E6%94%AF.md)
- `try`　划出可能失败的代码，异常发生后跳过该块剩余语句。 [↗ 027](027%20%E5%BC%82%E5%B8%B8%E6%8D%95%E8%8E%B7%E4%B8%8E%E5%88%86%E6%94%AF.md)

</details>

## 独立审查

拼错关键字时检查失败发生在绑定阶段还是函数内部。

[动手实验](../appendix/studio.md) · 052 签名绑定会提前拒绝什么？

---

[English](../en/book/133%20Binding%20tool%20arguments%20with%20inspect.md) · [目录](../SUMMARY.md) · [← 132](132%20%E9%97%AD%E5%8C%85%E4%B8%8E%E5%AD%97%E8%8A%82%E7%A0%81%E5%8F%96%E5%80%BC.md) · [134 →](134%20%E8%99%9A%E6%8B%9F%E7%8E%AF%E5%A2%83%E4%B8%8E%E4%BE%9D%E8%B5%96%E7%BA%A6%E6%9D%9F.md)
