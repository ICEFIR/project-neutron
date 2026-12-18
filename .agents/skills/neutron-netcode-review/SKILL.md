---
name: neutron-netcode-review
description: Multiplayer stability and netcode review checklist for Project Neutron. Use before landing any NeoForge CustomPacketPayload, state sync, client prediction, or lifecycle change.
---

# Neutron Multiplayer Stability Review

## When to use

Load whenever adding or modifying packets, client prediction, chunk/sub-level tracking, or server tick scheduling.

## Procedure

1. Read [architecture.md](../../../docs/design/architecture.md) (Multiplayer Stability & Networking Architecture).
2. Run `just mod-nettest` and `just sim-soak`.

## Checklist

- **Server authority:** Clients never decide shield breaks, EMP triggers, missile interceptions, detonations, or reactor states (D-004).
- **4-tier bandwidth budget:** Every outbound packet is classified P0–P3 and scheduled through `NetworkBudgetManager` so huge AC6 salvos never trigger Netty overflows; P3 cosmetics shed first (D-008).
- **Generational handles:** Packets reference `(index, generation)` handles and clients silently drop stale generations (D-008).
- **Late-join & tracking snapshots:** Joining mid-battle, changing dimensions, or entering tracking range sends a compact snapshot of active shields, beams, reactors, and live salvos.
- **No entity-per-missile sync:** Missile salvos sync as compact spawn descriptors + delta events + low-rate quantized drift corrections (D-007).
