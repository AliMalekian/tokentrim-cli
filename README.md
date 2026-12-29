<div align="center">
  <img src="assets/logo.png" alt="TokenTrim Logo" width="128" height="128" />
  <h1>TokenTrim</h1>
  <p><strong>Context Packer &amp; Token Reducer for Claude Code, Codex, Antigravity &amp; LLM Workflows</strong></p>

  <p>
    <img src="https://img.shields.io/badge/Python-3.8%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.8+" />
    <img src="https://img.shields.io/badge/Zero%20Dependencies-Stdlib%20Only-22C55E?style=flat-square" alt="Zero Dependencies" />
    <img src="https://github.com/AliMalekian/tokentrim-cli/actions/workflows/ci.yml/badge.svg" alt="CI Status" />
    <img src="https://img.shields.io/badge/License-MIT-F59E0B?style=flat-square" alt="MIT License" />
  </p>
</div>

---

## Why TokenTrim?

Pasting raw build logs, repeated stack traces, or huge folders burns tokens fast and confuses AI coding agents.

**TokenTrim** is a **single-file, zero-dependency** CLI tool that:
- Strips ANSI color codes & optional timestamps
- Collapses repeated log lines into `... (N repeated line(s) omitted)`
- Minifies excessive blank lines
- Packs project directories into clean Markdown while ignoring `node_modules`, `.git`, `venv`, `dist`, `build`, `__pycache__`, and more
- Reports **exact token savings (`~tokens` and `%`)**

---

## Quick Start

```bash
# Interactive menu
python tokentrim.py

# Trim a noisy log file
python tokentrim.py trim app.log --strip-timestamps -o app.clean.log

# Pipe logs straight through stdin
npm test 2>&1 | python tokentrim.py trim --max-lines 150

# Pack a project folder into a clean Markdown context
python tokentrim.py pack . --ext py,ts,md -o context.md
```

---

## License

Released under the [MIT License](LICENSE).
