[English](en/CONTRIBUTING.md) · [全书目录](SUMMARY.md)

# 校订约定

[1.2 实验室维护与离线打包](visualizations/studio/README.md) · 新交互可运行 `node tests/studio.cjs` 验收。

[目录](SUMMARY.md)　 /　 首先给出章号、运行版本、输入、预期与实际结果。示例使用虚构数据，提交前去除个人路径与凭据。

每个例子都要解释新知识、逐行交代动机，并简短复习旧知识。每章的两个 Python 代码块分别对应 examples 和 exercises 下的同号文件。改动时同步答案与回放，避免修改输出去掩盖错误。外部框架内容与标准库主线分开。

标准库验收在仓库根目录运行 `python tests/check.py`。包含第三方实验时参照[框架环境](frameworks/README.md)。阅读器是带有制作时运行记录的静态快照。更新正文时还需同步阅读器中的章节数据，在桌面和窄屏上检查错误路径、行号、变量及输出。单元测试不会自动操作浏览器。


可选浏览器验收在配有 Playwright 和 Edge 的本机运行 `node tests/reader.cjs`，用离线浏览器上下文检查中英文、学习资料、改动版、自测、进度、深色模式和窄屏布局。
