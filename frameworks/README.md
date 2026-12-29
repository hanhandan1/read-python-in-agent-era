[English](../en/frameworks/README.md) · [全书目录](../SUMMARY.md)

# 框架实验

[逐行讲解与预期输出](../appendix/frameworks.md) · [目录](../SUMMARY.md)

正文和综合项目不依赖这些库。下列命令仅用于想复现实验的 Windows 读者。在仓库根目录创建独立虚拟环境，安装时会从 pip 配置的软件源下载依赖。已存在同名环境时请使用一个新的目录名。清单记录本次验证的五个直接依赖版本，没有锁定间接依赖。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r frameworks/requirements.txt
.\.venv\Scripts\python.exe tests/check.py --frameworks
```

- [pydantic](demo_pydantic.py)
- [fastapi](demo_fastapi.py)
- [httpx](demo_httpx.py)
- [requests](demo_requests.py)
- [sqlalchemy](demo_sqlalchemy.py)
