---
kind: rule
area: platform
last_verified: 2026-12-17
---

# Worker rules

Adapted from `platinumlogic`'s agent workflow for a single-repo Rust + Minecraft (NeoForge) project.

## Precedence and deciding

- **Precedence.** Root [AGENTS.md](../../AGENTS.md) binds every agent. Load any matching repo skill in `.agents/skills/` before starting domain work.
- **Decide reversible technical matters.** Pick the cleanest option, record a one-line reason, and keep moving. Add a decision entry in `docs/decisions/YYYY-MM.md` when locking an architecture, balance, or public contract choice.
- **Escalate owner items only.** Ask the owner for new paid services/API keys, target Minecraft/mod version changes, major scope pivots, or reversing an explicit decision.
- **Check premises.** If two fixes fail the same check, stop and test the underlying assumption before a third attempt.
- **Second similar defect.** Stop patching symptoms; propose a structural fix and add an automated check in [enforcement.md](enforcement.md).

## Working cleanly

- **Small, focused changes.** One subsystem or vertical slice per branch/PR. Delete replaced code in the same change—no stopgaps or compatibility shims before release.
- **Git hygiene.** Park unfinished work on `wip/<topic>` branches. Never `git add -A` blindly; inspect `git diff --stat` before committing.
- **Docs stay current.** Run `just docs-check --write` whenever you add, move, or retitle a doc or add a decision entry.
- **Tests before push.** Run the cheapest layer first (`just sim-test` → `just mod-gametest` → `just docs-check`). Never rely on wall-clock timing in tests; step simulation ticks deterministically.

## Review discipline

- **Independent review on major milestones.** Before merging a new simulation kernel, FFI layout change, netcode packet, or Sable integration, run a fresh-agent diff review checking every changed line against [AGENTS.md](../../AGENTS.md) and the relevant skill.
- **No speculative defensive code.** Follow surrounding patterns; test the behavior you changed without piling on redundant mock-heavy tests.

## Handoffs

- Before stopping mid-task (blocked, context limit, or end of session), write a handoff in `.agent-tmp/handoffs/` following [handoff.md](handoff.md) so the next agent can resume without re-discovering state.
