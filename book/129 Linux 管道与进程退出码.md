[English](../en/book/129%20Linux%20pipes%20and%20exit%20codes.md) · [目录](../SUMMARY.md) · [← 128](128%20Linux%20%E8%B7%AF%E5%BE%84%E4%B8%8E%E5%B7%A5%E4%BD%9C%E7%9B%AE%E5%BD%95.md) · [130 →](130%20%E6%8A%8A%E8%84%9A%E6%9C%AC%E5%8F%98%E6%88%90%E5%91%BD%E4%BB%A4%E8%A1%8C%E9%97%AE%E7%AD%94.md)

第 19 篇 · 脚本怎样在系统里运行 · 129 / 158

# 129　Linux 管道与进程退出码

先复习 · [087 进程边界和 GIL](087%20%E8%BF%9B%E7%A8%8B%E9%9A%94%E7%A6%BB%E4%B8%8E%20GIL.md) · [072 文本读到一半，下一次 read 从哪儿开始？](072%20%E6%96%87%E6%9C%AC%E7%BC%96%E7%A0%81%E4%B8%8E%E8%AF%BB%E5%8F%96%E4%BD%8D%E7%BD%AE.md)

CPU 执行指令，内存留住进程的工作数据，磁盘上的脚本只是输入。Linux 里常把一个程序的标准输出接到另一个的标准输入。助手怎样知道上游成功了？

## 先预测，再运行

[原例源码](../examples/129.py) · [回放说明](../visualizations/README.md)

```python
import subprocess, sys
script = "import sys; print('ready'); sys.exit(0)"
job = subprocess.run([sys.executable, "-B", "-c", script], capture_output=True, text=True)
print(job.stdout.strip(), job.returncode == 0)
```

## 逐行精读

|行|代码|读法|
|---:|---|---|
|1|`import subprocess, sys`|导入进程工具与当前解释器信息。|
|2|`script = "import sys; print('ready'); sys.exit(0)"`|固定子程序，避免拼接用户命令。|
|3|`job = subprocess.run([sys.executable, "-B", "-c", script], capture_output=True, text=True)`|参数按项传递，等待退出，把两路输出解码为文本。|
|4|`print(job.stdout.strip(), job.returncode == 0)`|分开核实内容和状态。|

**运行输出**

```text
ready True
```

<details><summary>主线程执行行序</summary>

`1 → 2 → 3 → 4`

重复行可能是循环或函数调用。省略库内部事件。

</details>

### 随行复习

- `subprocess.run`　启动子进程并等待完成。结果中的 returncode 表示退出状态，捕获输出需显式开启。 [↗ 129](129%20Linux%20%E7%AE%A1%E9%81%93%E4%B8%8E%E8%BF%9B%E7%A8%8B%E9%80%80%E5%87%BA%E7%A0%81.md)
- `strip`　去掉两端指定字符，省略时移除两端空白，不改中间内容。 [↗ 016](016%20%E5%AD%97%E7%AC%A6%E4%B8%B2%E6%8B%86%E5%88%86%E4%B8%8E%E6%8B%BC%E6%8E%A5.md)
- `[]`　单独用能建列表，跟在对象后取元素或切片，类型标注里用来补充元素等类型。 [↗ 015](015%20%E7%B4%A2%E5%BC%95%E4%B8%8E%E5%88%87%E7%89%87.md)
- `.`　按名称取得属性或方法。方法后跟括号才会发起调用。 [↗ 005](005%20import%20%E4%B8%8E%E6%A0%87%E5%87%86%E5%BA%93.md)

## 为什么这样写

进程结束后父进程取得退出码。读 subprocess.run 中的 communicate 和 poll，分别追输出和状态。AI 若只判断 stdout 非空，失败时留下的半份索引也会进库。诊断信息应另走 stderr。

[回到贯穿项目](../projects/assistant/README.md) · [库与源码阅读](../appendix/toolkit.md)

[分步图解 12 · 进程的两份结果](../visualizations/README.md#lab12)

## 换个条件再读一遍

退出码改成 2，文字还在吗？　[练习文件](../exercises/129.py)

```python
import subprocess, sys
script = "import sys; print('ready'); sys.exit(2)"
job = subprocess.run([sys.executable, "-B", "-c", script], capture_output=True, text=True)
print(job.stdout.strip(), job.returncode == 0)
```

<details><summary>核对改动、输出与答案</summary>

```diff
@@ -2 +2 @@
-script = "import sys; print('ready'); sys.exit(0)"
+script = "import sys; print('ready'); sys.exit(2)"
```

```text
ready False
```

写入先发生，正常退出时缓冲被刷新。仍能读到 ready，但本例只接受 0，不能继续索引。

`1 → 2 → 3 → 4`

|行|代码|读法|
|---:|---|---|
|1|`import subprocess, sys`|导入进程工具与当前解释器信息。|
|2|`script = "import sys; print('ready'); sys.exit(2)"`|写入先发生，正常退出时缓冲被刷新。仍能读到 ready，但本例只接受 0，不能继续索引。|
|3|`job = subprocess.run([sys.executable, "-B", "-c", script], capture_output=True, text=True)`|参数按项传递，等待退出，把两路输出解码为文本。|
|4|`print(job.stdout.strip(), job.returncode == 0)`|分开核实内容和状态。|

- `subprocess.run`　启动子进程并等待完成。结果中的 returncode 表示退出状态，捕获输出需显式开启。 [↗ 129](129%20Linux%20%E7%AE%A1%E9%81%93%E4%B8%8E%E8%BF%9B%E7%A8%8B%E9%80%80%E5%87%BA%E7%A0%81.md)
- `strip`　去掉两端指定字符，省略时移除两端空白，不改中间内容。 [↗ 016](016%20%E5%AD%97%E7%AC%A6%E4%B8%B2%E6%8B%86%E5%88%86%E4%B8%8E%E6%8B%BC%E6%8E%A5.md)
- `[]`　单独用能建列表，跟在对象后取元素或切片，类型标注里用来补充元素等类型。 [↗ 015](015%20%E7%B4%A2%E5%BC%95%E4%B8%8E%E5%88%87%E7%89%87.md)
- `.`　按名称取得属性或方法。方法后跟括号才会发起调用。 [↗ 005](005%20import%20%E4%B8%8E%E6%A0%87%E5%87%86%E5%BA%93.md)

</details>

## 独立审查

让子进程输出正常文本却返回非零状态，检查管道判定依据。

[动手实验](../appendix/studio.md) · 012 如何区分正常输出与进程失败？

---

[English](../en/book/129%20Linux%20pipes%20and%20exit%20codes.md) · [目录](../SUMMARY.md) · [← 128](128%20Linux%20%E8%B7%AF%E5%BE%84%E4%B8%8E%E5%B7%A5%E4%BD%9C%E7%9B%AE%E5%BD%95.md) · [130 →](130%20%E6%8A%8A%E8%84%9A%E6%9C%AC%E5%8F%98%E6%88%90%E5%91%BD%E4%BB%A4%E8%A1%8C%E9%97%AE%E7%AD%94.md)
