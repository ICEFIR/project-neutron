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

## Review discipline and verification loop

- **Run parallel gates before push.** Run `just gates docs-check workflow-test sim-test sim-soak mod-build` to record `.rc` + `.log` evidence at `HEAD` ([testing-strategy.md](../testing-strategy.md)).
- **Independent review with patch IDs.** Run `just review-id` to get the stable patch ID and `.agent-tmp/reviews/<patch-id>.md`. Before landing any non-doc change, get a fresh-agent deep review (another model family when available) using the matching `.agents/skills/` checklist. Fix every finding (max 3 scoped rounds) until the record ends `Verdict: ready`.
- **Verify before push.** Run `just verify-patch` (or `just verify-patch --docs-only` for markdown-only commits) and record `Reviewed: <patch-id>` and `Skills: <list>` trailers on the landed commit.
- **No speculative defensive code.** Follow surrounding patterns; test the behavior you changed without piling on redundant mock-heavy tests.

## Handoffs

- Before stopping mid-task (blocked, context limit, or end of session), write a handoff in `.agent-tmp/handoffs/` following [handoff.md](handoff.md) so the next agent can resume without re-discovering state.
