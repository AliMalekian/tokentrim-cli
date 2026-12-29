<div align="center">
  <img src="assets/logo.png" alt="TokenTrim Logo" width="128" height="128" />
  <h1>TokenTrim</h1>
  <p><strong>Zero-Dependency Context Packer &amp; Token Reducer for Claude Code, Codex, Antigravity &amp; LLM Workflows</strong></p>

  <p>
    <img src="https://img.shields.io/badge/Python-3.8%2B-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.8+" />
    <img src="https://img.shields.io/badge/Antigravity%20%7C%20Claude%20%7C%20Codex-Plugin%20Ready-8B5CF6?style=flat-square" alt="Agent Ready" />
    <img src="https://img.shields.io/badge/Zero%20Dependencies-Stdlib%20Only-22C55E?style=flat-square" alt="Zero Dependencies" />
    <img src="https://github.com/AliMalekian/tokentrim-cli/actions/workflows/ci.yml/badge.svg" alt="CI Status" />
    <img src="https://img.shields.io/badge/License-MIT-F59E0B?style=flat-square" alt="MIT License" />
  </p>
</div>

---

## Why TokenTrim?

Raw build logs, repeated stack traces, ANSI escape codes, and giant `node_modules` folders waste LLM context window and money.

**TokenTrim** trims noisy text and packs project folders into clean, token-efficient Markdown — with a real before/after token savings summary.

## Key Features
- Strips ANSI color codes and optional leading timestamps
- Collapses consecutive duplicate lines into `... (N repeated line(s) omitted)`
- Collapses excessive blank lines
- Automatically ignores `.git`, `node_modules`, `__pycache__`, `venv`, `dist`, `build`, `.next`, `target`, and `.cache`
- Reports exact line & estimated token savings (`~tokens` and `%`)

## Usage by Platform

### Standalone CLI & Interactive Menu
``bash
python tokentrim.py
python tokentrim.py trim app.log --strip-timestamps -o app.clean.log
npm test 2>&1 | python tokentrim.py trim --max-lines 150
python tokentrim.py pack . --ext py,ts,js,md -o context.md
``

### Antigravity / Claude Code / Codex Packaging
- **Antigravity:** `plugin.json` + `skills/tokentrim/SKILL.md`
- **Claude Code:** `.claude-plugin/plugin.json` + `skills/tokentrim/SKILL.md`
- **Codex:** `AGENTS.md` + `skills/tokentrim/SKILL.md`

## Testing
``bash
python -m unittest discover -v
``

## License
Released under the [MIT License](LICENSE).

---

## Complete Zero-Dependency Toolkit

### AI Agent & Developer Tools
| Tool | Purpose |
| :--- | :--- |
| **[Smart RTL](https://github.com/AliMalekian/smart-rtl)** | BiDi RTL/LTR Markdown converter & VS Code extension keeping code blocks strictly LTR |
| **[AgentGuard](https://github.com/AliMalekian/agentguard-cli)** | Command safety shield & `PreToolUse` JSON hook for AI coding agents |
| **[TokenTrim](https://github.com/AliMalekian/tokentrim-cli)** | Log compressor, context packer & token-savings estimator |
| **[PromptSync](https://github.com/AliMalekian/promptsync-cli)** | Sync one `PROMPT_RULES.md` across CLAUDE.md, AGENTS.md, .cursorrules, Copilot & Antigravity |
| **[MCP-Doctor](https://github.com/AliMalekian/mcp-doctor)** | MCP JSON config health checker across Claude, Cursor, VS Code & Antigravity |

### Windows & Linux System Tools
| Tool | Purpose |
| :--- | :--- |
| **[NetFix](https://github.com/AliMalekian/netfix-tool)** | Network repair, proxy/DNS reset, captive portal helper & live speed monitor |
| **[PortGuard](https://github.com/AliMalekian/portguard-tool)** | Port inspector, conflict detector, dev-port dashboard & process manager |
| **[DiskRescue](https://github.com/AliMalekian/diskrescue-tool)** | Storage analyzer, large-file finder & safe temp/dev cache cleaner |
| **[PCInspect](https://github.com/AliMalekian/pcinspect-tool)** | Used PC hardware health checker, battery report & CPU/RAM/Disk benchmark |
| **[SpeedTune](https://github.com/AliMalekian/speedtune-tool)** | Low-resource performance tuner, Hibernate/Sleep & startup app manager |
