---
trigger: always_on
---

# Antigravity quirks

- Root `AGENTS.md` is loaded automatically; read `docs/agents/worker.md` and the relevant design doc in `docs/design/` yourself before editing.
- Put scratch files, review notes, and handoffs under `.agent-tmp/`, never `/tmp`.
- When creating skills under `.agents/skills/<name>/`, keep `SKILL.md` under 16 KB and 500 lines; symlink `.claude/skills/<name>` if Claude Code is used alongside Antigravity.
