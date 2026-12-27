<h1 align="center">
  <img src="docs/assets/banner.svg" width="100%" alt="pin-maze — An experimental filesystem tree">
</h1>

<p align="center">

  <!-- Core -->
  ![GitHub License](https://img.shields.io/github/license/H0NEYP0T-466/pin-maze?style=for-the-badge&color=brightgreen)
  ![GitHub Stars](https://img.shields.io/github/stars/H0NEYP0T-466/pin-maze?style=for-the-badge&color=yellow)
  ![GitHub Forks](https://img.shields.io/github/forks/H0NEYP0T-466/pin-maze?style=for-the-badge&color=blue)
  ![GitHub Issues](https://img.shields.io/github/issues/H0NEYP0T-466/pin-maze?style=for-the-badge&color=red)
  ![GitHub Pull Requests](https://img.shields.io/github/issues-pr/H0NEYP0T-466/pin-maze?style=for-the-badge&color=orange)
  ![Contributions Welcome](https://img.shields.io/badge/Contributions-Welcome-brightgreen?style=for-the-badge)

  <!-- Activity -->
  ![Last Commit](https://img.shields.io/github/last-commit/H0NEYP0T-466/pin-maze?style=for-the-badge&color=purple)
  ![Commit Activity](https://img.shields.io/github/commit-activity/m/H0NEYP0T-466/pin-maze?style=for-the-badge&color=teal)
  ![Repo Size](https://img.shields.io/github/repo-size/H0NEYP0T-466/pin-maze?style=for-the-badge&color=blueviolet)
  ![Code Size](https://img.shields.io/github/languages/code-size/H0NEYP0T-466/pin-maze?style=for-the-badge&color=indigo)

  <!-- Languages -->
  ![Top Language](https://img.shields.io/github/languages/top/H0NEYP0T-466/pin-maze?style=for-the-badge&color=critical)
  ![Languages Count](https://img.shields.io/github/languages/count/H0NEYP0T-466/pin-maze?style=for-the-badge&color=success)

  <!-- Community -->
  ![Discussions](https://img.shields.io/github/discussions/H0NEYP0T-466/pin-maze?style=for-the-badge&color=blue)
  ![Documentation](https://img.shields.io/badge/Docs-Available-green?style=for-the-badge&logo=readthedocs&logoColor=white)
  ![Open Source Love](https://img.shields.io/badge/Open%20Source-%E2%9D%A4-red?style=for-the-badge)

</p>

**Hide your files behind a 4-digit PIN path in a maze of decoy directories.**

---

## 🔗 Links

- [Demo / Usage](#-usage)
- [Documentation](#-table-of-contents)
- [Issues](https://github.com/H0NEYP0T-466/pin-maze/issues)
- [Contributing](CONTRIBUTING.md)

---

## 📑 Table of Contents

- [Description](#-description)
- [Features](#-features)
- [Installation](#-installation)
- [Usage](#-usage)
- [Folder Structure](#-folder-structure)
- [Tech Stack](#-tech-stack)
- [Dependencies & Packages](#-dependencies--packages)
- [Contributing](#-contributing)
- [License](#-license)
- [Security](#-security)
- [Code of Conduct](#-code-of-conduct)

---

## 📖 Description

**PIN-Based Filesystem Maze** is a fun, experimental CLI tool that buries a file deep inside a recursive directory tree. The only way to retrieve it is to know the 4-digit PIN — each digit is a directory level (`PIN 4660` → `base/4/6/6/0/secret.txt`). Every other branch is flooded with decoy files to confuse anyone snooping around.

No encryption. No external dependencies. Just obscurity through sheer filesystem chaos.

---

## ✨ Features

- **PIN-based path generation** — 4-digit PIN maps to a unique 4-level directory path.
- **Decoy files** — populate every non-PIN branch with realistic-looking junk.
- **Recursive 0-9 tree** — each level spawns 10 subdirectories (`10^4 = 10,000` leaf folders).
- **Colorful terminal output** — ANSI-colored banners, steps, and tree view.
- **Visual tree display** — highlights the PIN path in green.
- **Logging** — every operation logged with timestamps to `.pin_maze_logs/`.
- **Zero dependencies** — pure Python 3 standard library.
- **Cross-platform** — works on Linux, macOS, and Windows.

---

## 🚀 Installation

### Prerequisites

- **Python 3.10+** (uses `match`/`case` style type hints and `tuple[...]` syntax)

### Setup

```bash
# Clone the repo
git clone https://github.com/H0NEYP0T-466/pin-maze.git
cd pin-maze

# No pip install needed — just run it
python pin_maze.py --help
```

---

## ⚡ Usage

### CLI

```bash
# Basic usage — hide a file behind PIN 4660
python pin_maze.py --base ./vault --file ./secret.txt --pin 4660

# Add more decoys per level (default: 3)
python pin_maze.py --base ./vault --file ./secret.txt --pin 4660 --decoys 5

# Disable colors (for non-TTY / piping)
python pin_maze.py --base ./vault --file ./secret.txt --pin 0000 --no-color

# Quiet mode — suppress banner and tree
python pin_maze.py --base ./vault --file ./secret.txt --pin 4660 --quiet
```

### Arguments

| Flag | Short | Required | Default | Description |
|------|-------|----------|---------|-------------|
| `--base` | `-b` | ✅ | — | Base directory where the maze is created |
| `--file` | `-f` | ✅ | — | Path to the file you want to hide |
| `--pin` | `-p` | ✅ | — | 4-digit PIN (e.g., `4660`) |
| `--decoys` | `-d` | ❌ | `3` | Number of decoy files per leaf folder |
| `--no-color` | — | ❌ | `False` | Disable ANSI color output |
| `--quiet` | `-q` | ❌ | `False` | Suppress non-essential output |

### Retrieve Your File

```bash
# Navigate the PIN path
cd ./vault/4/6/6/0/

# Your file is here
cat secret.txt
```

---

## 📂 Folder Structure

```
pin-maze/
├── pin_maze.py          # Main CLI script (single-file tool)
├── run_commands.txt     # Example command reference
├── secret.txt           # Demo secret file
├── README.md            # Project documentation
├── LICENSE              # MIT License
├── CONTRIBUTING.md      # Contribution guidelines
├── SECURITY.md          # Security policy
├── CODE_OF_CONDUCT.md   # Community code of conduct
└── .github/
    ├── ISSUE_TEMPLATE/
    │   ├── bug_report.yml
    │   ├── feature_request.yml
    │   └── config.yml
    └── pull_request_template.md
```

---

## 🛠 Tech Stack

### Languages

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

### Frameworks & Libraries

![argparse](https://img.shields.io/badge/argparse-009688?style=for-the-badge&logo=python&logoColor=white)
![pathlib](https://img.shields.io/badge/pathlib-4CAF50?style=for-the-badge&logo=python&logoColor=white)
![logging](https://img.shields.io/badge/logging-FF9800?style=for-the-badge&logo=python&logoColor=white)
![shutil](https://img.shields.io/badge/shutil-9C27B0?style=for-the-badge&logo=python&logoColor=white)

### DevOps / Tools

![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![Markdown](https://img.shields.io/badge/Markdown-000000?style=for-the-badge&logo=markdown&logoColor=white)

---

## 📦 Dependencies & Packages

This project uses **only the Python 3 standard library**. No external packages are required.

**Runtime Dependencies**

> No external dependencies detected — uses Python standard library only.

Modules used:

- `argparse` — CLI argument parsing
- `logging` — structured log output with file handlers
- `os` — filesystem operations
- `random` — decoy sampling and content selection
- `shutil` — file move operations
- `sys` — stdout checks and exit codes
- `datetime` — log timestamp formatting
- `pathlib` — modern path manipulation

**Dev / Build / Test Dependencies**

> No dev dependencies configured. Add a `requirements-dev.txt` or `pyproject.toml` if you introduce testing/linting tools (e.g., `pytest`, `ruff`, `mypy`).

---

## 🤝 Contributing

We welcome contributions! Please read our [Contributing Guide](CONTRIBUTING.md) for details on forking, code style, and submitting pull requests.

---

## 📜 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 🛡 Security

Please review our [Security Policy](SECURITY.md) for information on reporting vulnerabilities and our disclosure process.

---

## 📏 Code of Conduct

This project adheres to the [Contributor Covenant Code of Conduct](CODE_OF_CONDUCT.md). By participating, you are expected to uphold this code.

---

<p align="center">Made with ❤ by <a href="https://github.com/H0NEYP0T-466">H0NEYP0T-466</a></p>
