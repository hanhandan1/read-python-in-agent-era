# Py.Read 1.2 · 实验室维护 / Studio maintenance

单文件阅读器位于 [index.html](../index.html)。打开 [studio.html](../studio.html) 直接进入实验目录。浏览器无需服务或网络。所有路径以仓库根目录为起点。

Open [Studio](../studio.html) beside the standalone reader. No service or network is required. Run maintenance commands from the repository root.

| 文件 / Source | 内容 / Purpose |
|---|---|
| ROADMAP.md · en/ROADMAP.md | 六条路线的顺序和章号必须一致，打包时同步阅读器 / Keep chapter IDs in the same order in both files. The build updates both reader views. |
| labs.txt | 12 类观察题、章节映射与可调模型 / prompts, chapter IDs and optional model names |
| reviews.txt | 与章号一一对应的双语审查题 / one bilingual review per chapter |
| course.txt | 审查、专题、库、项目文案 / review levels, deep dives, libraries and project notes |
| simulations.js | 本地状态模型与 SVG / local simulation state and SVG |
| studio.js | 点读、播放器、学习记录 / token reader, playback and progress |
| workshop.js | 练习、受限编辑器、路线 / practice, limited interpreter and course views |
| studio.css | 主题、动画与移动布局 / theme, motion and responsive layout |
| course.py | 双语 Markdown、资料页与源码节选 / Markdown, guides and code excerpts |
| build.py | 读取现有章节数据，更新离线单文件 / repack the existing offline reader |

```powershell
python -B visualizations/studio/build.py
python -B tests/check.py
node tests/reader.cjs
node tests/studio.cjs
```

构建保留现有阅读器中的两套正文数据和旧实验编号，同时重建附录与项目节选。修改章节 Python 时，先同步章节文本、回放、习题和答案。仅在审查过例子后使用 `python -B visualizations/studio/record_types.py`。这个脚本实际运行全书的原例与习题，控制流或输出不同会中止。浏览器测试需要本地 Edge 和 Playwright。可选的 `python -B frameworks/validated_call.py` 需要 Pydantic 2。

The build preserves the two embedded book editions and first sixteen lab IDs. Keep source, traces, exercises and answers in sync. Run `python -B visualizations/studio/record_types.py` only after reviewing the examples. It executes all example and exercise files, stopping on control-flow or output drift. Browser checks require local Edge and Playwright. The optional validated_call.py demo uses Pydantic 2.
