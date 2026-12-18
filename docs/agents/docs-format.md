---
kind: rule
area: platform
last_verified: 2026-12-17
---

# Docs format

Where each kind of knowledge lives, how big it may be, and how `just docs-check` holds docs to it (`scripts/docs-check.py`, [enforcement.md](enforcement.md)). Style basis: Diátaxis (one doc, one mode) and MADR for decisions.

## One home per kind

| Kind | Home | Cap |
|---|---|---|
| Binding core (always or never, every agent) | root `AGENTS.md` | 12 KB hard |
| Agent process rules | `docs/agents/*.md` | 12 KB each |
| Procedures and checklists | `.agents/skills/<name>/SKILL.md` + `references/` | `SKILL.md` 16 KB & 500 lines; references 15 KB |
| Design and architecture (current system only) | `docs/design/*.md` | no cap |
| Plans (work with an end) | `docs/plans/*.md` with `expires:` date | no cap |
| How-to and runbooks | `docs/ops/*.md` | no cap |
| Decisions | `docs/decisions/YYYY-MM.md` + generated `index.md` | entries at most 6 lines |
| Scratch, reviews, handoffs | `.agent-tmp/` (gitignored) | — |

Rules for every kind:

- **State each rule once** and link to it everywhere else.
- **Design docs describe only the current system or active design.** No build logs, commit SHAs, or "previously X".
- **Delete completed or superseded plans** after folding lasting design into `docs/design/`; git keeps the history.
- **Record retired names** in `config/docs-check.toml` so stale references fail `just docs-check`.
- **No per-tool root rule files.** No root `CLAUDE.md` or `GEMINI.md`.

## Frontmatter

Every hand-written doc under `docs/` starts with:

```yaml
---
kind: rule | design | howto | reference | plan | decision
area: platform | sim | mod | assets | gameplay | multiplayer | ops
status: current | draft
last_verified: 2026-12-17
expires: 2027-03-01   # plans only
---
```

`AGENTS.md`, `SKILL.md`, and generated indexes (`docs/README.md`, `docs/decisions/index.md`) take none.

## Decision entry format

In `docs/decisions/YYYY-MM.md` (at most 6 lines per entry):

```markdown
### D-001 · 2026-12-17 · owner · Short title
Decision: what was decided.
Why: concise rationale.
Applies in: AGENTS.md; docs/design/architecture.md
Supersedes: none
```

IDs are global and sequential. Never edit an existing entry except to append ` · Superseded by: D-NNN` to its `Supersedes:` line. Run `just docs-check --write` to regenerate `docs/decisions/index.md` and `docs/README.md`.
