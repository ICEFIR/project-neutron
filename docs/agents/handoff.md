---
kind: rule
area: platform
last_verified: 2026-12-17
---

# Handoff format

Write `.agent-tmp/handoffs/<topic>-<N>.md` before stopping mid-task. Keep every section, writing `none` where empty.

```markdown
# <topic> handoff <N>, <UTC date and time>

## Goal and Done when
<goal and rerunnable done checks>

## Committed
<branch and SHAs>

## Uncommitted
<should be none: commit on wip/<topic>; otherwise explain>

## Next steps
<ordered, concrete steps ready to run without re-reading history>

## Decisions
<what was decided, why, and evidence>

## Gotchas
<traps hit: FFI quirks, Sable transforms, Gradle/Cargo issues>

## Paths and artifacts
<files, benchmarks, screenshots, or logs needed next>
```
