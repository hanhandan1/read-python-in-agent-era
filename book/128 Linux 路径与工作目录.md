[English](../en/book/128%20Linux%20paths%20and%20working%20directories.md) · [目录](../SUMMARY.md) · [← 127](127%20%E4%BB%8E%E5%86%85%E5%AD%98%E9%87%8C%E7%9A%84%E5%AD%97%E8%8A%82%E5%88%B0%E7%A3%81%E7%9B%98%E4%B8%8A%E7%9A%84%E6%96%87%E4%BB%B6.md) · [129 →](129%20Linux%20%E7%AE%A1%E9%81%93%E4%B8%8E%E8%BF%9B%E7%A8%8B%E9%80%80%E5%87%BA%E7%A0%81.md)

第 19 篇 · 脚本怎样在系统里运行 · 128 / 158

# 128　Linux 路径与工作目录

先复习 · [071 用 pathlib 看清路径的最后几段](071%20pathlib%20%E8%B7%AF%E5%BE%84%E8%A7%A3%E6%9E%90.md) · [127 从内存里的字节到磁盘上的文件](127%20%E4%BB%8E%E5%86%85%E5%AD%98%E9%87%8C%E7%9A%84%E5%AD%97%E8%8A%82%E5%88%B0%E7%A3%81%E7%9B%98%E4%B8%8A%E7%9A%84%E6%96%87%E4%BB%B6.md)

在项目根目录和 tests 子目录运行同一条命令，为什么打开的相对路径不同？从 Linux 的根目录 / 开始画目录树。

## 先预测，再运行

[原例源码](../examples/128.py) · [回放说明](../visualizations/README.md)

```python
import posixpath
cwd = "/repo"
name = "./notes/index.txt"
path = posixpath.join(cwd, name)
print(posixpath.normpath(path))
```

## 逐行精读

|行|代码|读法|
|---:|---|---|
|1|`import posixpath`|在任意系统上模拟 Linux 路径。|
|2|`cwd = "/repo"`|指定假想工作目录。|
|3|`name = "./notes/index.txt"`|点号代表当前目录。|
|4|`path = posixpath.join(cwd, name)`|把基准目录与相对名连接。|
|5|`print(posixpath.normpath(path))`|规整多余的点号，不访问磁盘。|

**运行输出**

```text
/repo/notes/index.txt
```

<details><summary>主线程执行行序</summary>

`1 → 2 → 3 → 4 → 5`

重复行可能是循环或函数调用。省略库内部事件。

</details>

### 随行复习

- `posixpath.join`　按斜杠路径规则连接各段。后面若出现绝对路径，先前基准会被丢弃。 [↗ 128](128%20Linux%20%E8%B7%AF%E5%BE%84%E4%B8%8E%E5%B7%A5%E4%BD%9C%E7%9B%AE%E5%BD%95.md)
- `import`　加载模块并绑定名字，导入时可能运行模块顶层代码。 [↗ 005](005%20import%20%E4%B8%8E%E6%A0%87%E5%87%86%E5%BA%93.md)
- `.`　按名称取得属性或方法。方法后跟括号才会发起调用。 [↗ 005](005%20import%20%E4%B8%8E%E6%A0%87%E5%87%86%E5%BA%93.md)

## 为什么这样写

进程把工作目录当相对路径起点。Linux 终端用 pwd 查看当前位置，用 ls 查看条目，cd 改变当前 shell 的目录。沿 posixpath.normpath 看字符串规整。AI 只靠规整字符串判断访问权限会遗漏符号链接。

[回到贯穿项目](../projects/assistant/README.md) · [库与源码阅读](../appendix/toolkit.md)

## 换个条件再读一遍

进入 tests 后同样的相对路径指到哪里？　[练习文件](../exercises/128.py)

```python
import posixpath
cwd = "/repo/tests"
name = "./notes/index.txt"
path = posixpath.join(cwd, name)
print(posixpath.normpath(path))
```

<details><summary>核对改动、输出与答案</summary>

```diff
@@ -2 +2 @@
-cwd = "/repo"
+cwd = "/repo/tests"
```

```text
/repo/tests/notes/index.txt
```

起点多了 tests，目标也多这一层。若文件应相对模块定位，应明确选择模块所在目录作为基准。

`1 → 2 → 3 → 4 → 5`

|行|代码|读法|
|---:|---|---|
|1|`import posixpath`|在任意系统上模拟 Linux 路径。|
|2|`cwd = "/repo/tests"`|起点多了 tests，目标也多这一层。若文件应相对模块定位，应明确选择模块所在目录作为基准。|
|3|`name = "./notes/index.txt"`|点号代表当前目录。|
|4|`path = posixpath.join(cwd, name)`|把基准目录与相对名连接。|
|5|`print(posixpath.normpath(path))`|规整多余的点号，不访问磁盘。|

- `posixpath.join`　按斜杠路径规则连接各段。后面若出现绝对路径，先前基准会被丢弃。 [↗ 128](128%20Linux%20%E8%B7%AF%E5%BE%84%E4%B8%8E%E5%B7%A5%E4%BD%9C%E7%9B%AE%E5%BD%95.md)
- `import`　加载模块并绑定名字，导入时可能运行模块顶层代码。 [↗ 005](005%20import%20%E4%B8%8E%E6%A0%87%E5%87%86%E5%BA%93.md)
- `.`　按名称取得属性或方法。方法后跟括号才会发起调用。 [↗ 005](005%20import%20%E4%B8%8E%E6%A0%87%E5%87%86%E5%BA%93.md)

</details>

## 独立审查

从项目根目录和测试目录各解析一次相对路径。

[动手实验](../appendix/studio.md) · 在本章展开调用栈与变量动画。

---

[English](../en/book/128%20Linux%20paths%20and%20working%20directories.md) · [目录](../SUMMARY.md) · [← 127](127%20%E4%BB%8E%E5%86%85%E5%AD%98%E9%87%8C%E7%9A%84%E5%AD%97%E8%8A%82%E5%88%B0%E7%A3%81%E7%9B%98%E4%B8%8A%E7%9A%84%E6%96%87%E4%BB%B6.md) · [129 →](129%20Linux%20%E7%AE%A1%E9%81%93%E4%B8%8E%E8%BF%9B%E7%A8%8B%E9%80%80%E5%87%BA%E7%A0%81.md)
