# Contributing to pin-maze

Thank you for your interest in contributing! This document outlines how to fork, develop, and submit changes to the project.

---

## 🚀 Getting Started

1. **Fork** the repository on GitHub.
2. **Clone** your fork locally:
   ```bash
   git clone https://github.com/YOUR_USERNAME/pin-maze.git
   cd pin-maze
   ```
3. **Create a branch** for your feature or fix:
   ```bash
   git checkout -b feat/your-feature-name
   # or
   git checkout -b fix/your-bug-fix
   ```

---

## 🛠 Development Setup

This project uses **Python 3.10+** with **no external dependencies**. No `pip install` is required.

```bash
# Verify your Python version
python --version  # Must be 3.10+

# Test the CLI
python pin_maze.py --help
```

---

## 📝 Code Style & Linting

Follow these conventions when contributing:

- **PEP 8** — standard Python style guide.
- **Type annotations** — all function signatures must include type hints.
- **Docstrings** — use Google-style or reST docstrings for public functions.
- **Naming** — `snake_case` for functions/variables, `PascalCase` for classes, `UPPER_SNAKE_CASE` for constants.
- **Line length** — aim for ≤ 100 characters.
- **Imports** — group as: stdlib → third-party → local. Sort alphabetically within groups.

Recommended tools (optional, not required):

```bash
# Formatting
pip install black ruff
black pin_maze.py
ruff check pin_maze.py
```

---

## 🧪 Testing

Currently this project has no test suite. If you contribute:

- Add tests under a `tests/` directory using **pytest**.
- Run with:
  ```bash
  pip install pytest
  pytest tests/ -v
  ```
- Aim for **80%+ coverage** on new code.
- Test both happy paths and error paths (invalid PINs, missing files, etc.).

---

## 🐛 Bug Reports

Found a bug? Open an issue using the **Bug report** template and include:

1. **Summary** — one-line description of the problem.
2. **Steps to reproduce** — numbered list.
3. **Expected behavior** — what should happen.
4. **Actual behavior** — what actually happened.
5. **Environment** — OS, Python version, terminal.
6. **Logs** — attach `.pin_maze_logs/` output if relevant.
7. **Severity** — `low`, `medium`, `high`, or `critical`.

---

## 💡 Feature Requests

Have an idea? Open an issue using the **Feature request** template and include:

1. **Problem statement** — what problem does this solve?
2. **Proposed solution** — your idea in detail.
3. **Alternatives considered** — what else did you think about?
4. **Scope** — what's in and out of scope?

---

## 📤 Pull Request Process

1. Ensure your branch builds and runs cleanly.
2. Update `README.md` if your change affects usage or features.
3. Reference any related issue (e.g., `Fixes #42`).
4. Fill out the PR template completely.
5. Request review from a maintainer.

PRs are reviewed within **7 days**. Feedback will be left as inline comments.

---

## 📚 Documentation Updates

If your change affects:

- **CLI flags** → update the Usage section in `README.md`.
- **Behavior** → update docstrings in `pin_maze.py`.
- **New features** → add an entry to the Features list in `README.md`.

---

## 🏷 Commit Convention

We follow [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add support for 6-digit PINs
fix: handle missing source file gracefully
docs: update usage examples
refactor: extract tree printer into module
test: add tests for validate_pin
chore: cleanup log directory
```

---

## ⚖️ Licensing

By contributing, you agree that your contributions will be licensed under the **MIT License**.

---

<p align="center">Thanks for helping make pin-maze better! 🔐</p>
