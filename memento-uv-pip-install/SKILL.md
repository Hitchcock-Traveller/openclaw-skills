---
name: memento-uv-pip-install
description: |
  Python包安装技能。使用uv pip安装和管理Python包。当Python导入失败并出现ModuleNotFoundError、用户要求安装包、或脚本需要缺少的依赖时使用。
allowed-tools: [Command(bash)]
tags: [python, pip, uv, package-installation, dependencies]
---

# uv-pip-install

Install and manage Python packages using uv pip.

## Quick start

```bash
# Install a package
uv pip install requests

# Install multiple packages
uv pip install pandas numpy matplotlib

# Install with extras
uv pip install httpx[http2]

# Check if a package is installed
uv pip show python-docx

# List all installed packages
uv pip list

# Upgrade a package
uv pip install --upgrade requests
```

## When to use

- Python import fails with `ModuleNotFoundError`
- User asks to install a Python package
- A script requires dependencies that are not installed

## Common module-to-package mappings

| Import name | Package name |
|-------------|--------------|
| cv2 | opencv-python |
| PIL | pillow |
| sklearn | scikit-learn |
| yaml | pyyaml |
| docx | python-docx |
| pptx | python-pptx |
| bs4 | beautifulsoup4 |
| dotenv | python-dotenv |
| lxml | lxml |
| fitz | PyMuPDF |
| jwt | pyjwt |
| Crypto | pycryptodome |
| aiohttp | aiohttp |
| fastapi | fastapi |
| uvicorn | uvicorn |
| httpx | httpx |
| jinja2 | Jinja2 |
| markdownify | markdownify |

## Workflow

1. If an import error occurs, extract the module name.
2. Map module name to package name if different (see table above).
3. Check if already installed: `uv pip show <package>`
4. If not installed: `uv pip install <package>`

## Troubleshooting

### Common issues

| Problem | Solution |
|---------|----------|
| `uv: command not found` | Install uv: `curl -LsSf https://astral.sh/uv/install.sh \| sh` |
| Package installs but import still fails | Check you're in the correct venv: `which python` |
| Version conflict | Pin version: `uv pip install package==1.2.3` |
| Build fails (C extension) | Install system deps: `brew install pkg-config` (macOS) |
| SSL certificate error | `uv pip install --trusted-host pypi.org package` |

## Notes

- Always run from the project directory so the correct `.venv` is used.
- Use `uv pip` (not plain `pip`) to ensure packages go into the uv-managed environment.
- For packages with C extensions, ensure build tools are installed.
