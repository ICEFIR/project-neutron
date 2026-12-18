---
name: neutron-loop
description: Autonomous development, verification, and review loop for Project Neutron (adapted from platinumlogic coordinator-checkin). Use for iterative milestone execution, checking CI health, running parallel gates, conducting fresh-agent patch reviews, and landing verified commits.
---

# Neutron Development & Verification Loop

## When to use

Load at the start of an autonomous milestone loop, scheduled check-in, or before landing a feature slice onto `main`.

## Procedure

1. **Read standing rules:** [AGENTS.md](../../../AGENTS.md), [coordinator.md](../../../docs/agents/coordinator.md), [testing-strategy.md](../../../docs/testing-strategy.md), and the active plan in `docs/plans/`.
2. **Check `main` CI health first:**
   - Run `gh run list -L 5`.
   - If the latest `main` workflow failed, inspect logs (`gh run view <id> --log-failed`) and fix forward before starting any new feature work.
3. **Select one vertical slice:**
   - Pick the highest-priority unblocked row from `docs/plans/m0-foundation.md` or `.agent-tmp/coordinator/BACKLOG.md`.
   - Load matching domain skills (`neutron-sim-review`, `neutron-sable-compat`, `neutron-netcode-review`).
4. **Build & iterate cheapest-first:**
   - Keep changes focused on one subsystem; delete superseded code in the same commit (no shims).
   - Run narrowest tests while iterating (`just sim-test`, `just mod-nettest`, or `just workflow-test`).
5. **Run auditable parallel gates:**
   - Commit on your working branch/HEAD so gates bind to an exact SHA.
   - Run `just gates docs-check workflow-test sim-test sim-soak mod-build`.
   - Fix any failing gate (never relax assertions or skip checks).
6. **Fresh-agent deep review (max 3 rounds):**
   - Run `just review-id` to obtain `<patch-id>` and `.agent-tmp/reviews/<patch-id>.md`.
   - Delegate a fresh reviewer (different model family when available) with the diff, gate log paths, and matching skills.
   - Reviewer writes `.agent-tmp/reviews/<patch-id>.md` ending `Verdict: ready` or `Verdict: not ready`.
   - Fix every finding, rerun `just gates ...`, and do a scoped re-check (max 3 rounds).
7. **Verify & land:**
   - Run `just verify-patch` (or `just verify-patch --docs-only` for markdown-only changes).
   - Amend commit trailers: `git commit --amend --no-edit --trailer "Reviewed: <patch-id>" --trailer "Skills: <list>"` (re-run `just gates` + `just verify-patch` if HEAD changed, or amend before final gate run).
   - Push `main` (do not poll CI after your last push; check it on the next loop pass).
   - Append one status line to `.agent-tmp/coordinator/log/` and update `BACKLOG.md`.

## Checklist

- `main` CI checked first; red `main` always fixed before new features.
- All required gates green at exact `HEAD` with `.rc` + `.log` evidence.
- Fresh-agent review record ends `Verdict: ready` for the exact `<patch-id>`.
- Escalate only [owner items](../../../docs/agents/coordinator.md#owner-list-escalate-only-these); decide everything else with a one-line reason.
