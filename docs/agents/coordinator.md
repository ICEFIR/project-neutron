---
kind: rule
area: platform
last_verified: 2026-12-17
---

# Coordinator & Autonomous Loop Rules

Binding for any coordinator or multi-step autonomous run in Project Neutron (adapted from `platinumlogic`, D-011). Workers follow [worker.md](worker.md).

## The loop

Every development cycle follows one repeatable loop (procedure in `.agents/skills/neutron-loop/SKILL.md`):

1. **Check `main` health first:** Run `gh run list -L 5`. If `main` CI is red, fixing it takes priority over all new features.
2. **Pick one vertical slice:** Take the next unblocked row from `docs/plans/*.md` or `.agent-tmp/coordinator/BACKLOG.md`.
3. **Iterate with cheapest tests:** Implement on a clean branch/worktree, running targeted tests (`just sim-test`, `just mod-nettest`) as you go.
4. **Run parallel gates:** Run `just gates docs-check workflow-test sim-test sim-soak mod-build` to collect immutable `.rc` + `.log` evidence at `HEAD`.
5. **Fresh-agent deep review (max 3 rounds):**
   - Run `just review-id` to get the stable patch ID and `.agent-tmp/reviews/<patch-id>.md`.
   - A fresh reviewer (different model family when available) checks every changed line against [AGENTS.md](../../AGENTS.md), the matching skill (`neutron-sim-review`, `neutron-sable-compat`, `neutron-netcode-review`), and the gate logs.
   - Round 1 reviews the full patch; rounds 2–3 are scoped re-checks of fixes only. If round 3 still is not ready, stop and simplify or escalate.
   - Review ends with `Verdict: ready` or `Verdict: not ready`.
6. **Verify & land:** Run `just verify-patch`, attach `Reviewed: <patch-id>` and `Skills: <list>` commit trailers, push `main`, and append a status line.

## Owner list (escalate only these)

Decide technical, architectural-detail, and reversible gameplay matters directly with a one-line reason (and a `docs/decisions/` entry when locking a design). Escalate to the owner—with a recommendation, evidence, and risk—only for:

- New paid services, API keys, or commercial assets/plugins;
- Changing target Minecraft, NeoForge, Create, or Sable major versions;
- Reversing an explicit owner decision in `docs/decisions/`;
- Switching build/CI infrastructure to a remote dev farm or changing repo visibility/licensing;
- Publishing public mod releases (Modrinth / CurseForge).

## Run state layout (gitignored)

```text
.agent-tmp/
  gates/<head>/<task>.<n>.{log,rc}     # immutable evidence from `just gates`
  reviews/<patch-id>.{md,commit}       # fresh-agent review record + verified SHA
  handoffs/<topic>-<n>.md              # structured handoff before stopping
  coordinator/
    BACKLOG.md                         # open items only: Running · Queued · Blocked
    log/YYYY-WW.md                     # append-only weekly milestone log
```

## Status line format

Append one line per milestone or landed commit (newest last, never edit old lines; `INCONCLUSIVE` never passes):

`<UTC time> | <unit> | <action or decision> | <why> | <SHA, gate dir, review id> | <landed, green, blocked on X>`
