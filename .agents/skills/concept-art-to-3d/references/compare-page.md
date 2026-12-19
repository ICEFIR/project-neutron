# Permanent Visual Comparison Hub & Satin-Metallic Art Direction

## 1. Always-Fresh Before / After Page (`latest-compare.html`)

Every visual iteration pass in Project Neutron publishes to **one permanent bookmarked page** so reviewers never have to hunt for scratch folders or new filenames:

- **Bookmarked viewer:** `docs/assets/concept/latest-compare.html`
- **Manifest:** `docs/assets/concept/compare-manifest.json`
- **Generator:** `just compare-page` (`python3 scripts/build_compare_page.py`)

### Workflow for Every Render Pass
1. Save the new hero render (e.g., `.agent-tmp/<pass>/<scene>.png` or `docs/assets/concept/<scene>-latest.jpg`).
2. Update that scene's `latest` / `latest_source`, `pass_label`, and `changes` list in `docs/assets/concept/compare-manifest.json` (preserve `before` as the locked baseline until the user explicitly promotes a new baseline).
3. Run `just compare-page`. It refreshes lightweight JPEG crops under `docs/assets/concept/compare/` and rewrites `docs/assets/concept/latest-compare.html` with:
   - **Interactive Drag-Wipe Sliders** (`Before ↔ Latest` AND a 1-click toggle to `Concept ↔ Latest`),
   - **Side-by-Side / Wipe** layout toggle,
   - **Synced `3×` assembly & `10×` nearest-neighbor (`image-rendering: pixelated`) crops**,
   - **Timestamp, git SHA, art-direction targets, and pass changelog**.
4. Tell the user to hit **Refresh (F5)** on `docs/assets/concept/latest-compare.html`.

---

## 2. Verified Satin-Metallic Concept-Art Block Direction (Pass 5)

Pure `Metallic = 0.0, Roughness = 0.86` across every metal and wood material makes gold collars, copper windings, and forged steel read like uniform matte clay, while pure high-contrast procedural noise makes 16×16 plates look speckled at `10×`. Use the **Pass 5 Satin-Metallic Concept-Art Blend** (`scripts/upgrade_skybattle_pass5.py`):

| Material Family | 16×16 Tile Construction | Metallic | Roughness | Specular | Micro-Bump |
|---|---|---:|---:|---:|---:|
| **Gold & Brass** (`Breech/Collar/Drive gold`, `Belt/Gear brass`) | 15–30% smooth base + crisp pale-lemon `1px` catch-edges, horizontal brushed grain (never repeating diagonal chevrons), subtle corner rivets | `0.36` | `0.44` | `0.46` | `0.032` |
| **Copper Windings** (`Winding/Rolled copper`, `Cast bronze`) | Vivid hammered salmon-copper ridges over deep dark grooves so coils read clearly between gold collars | `0.34` | `0.48` | `0.42` | `0.040` |
| **Hull Steel & Iron** (`Warm hull steel`, `Blackened hull iron`, `Cradle/Paddle iron`) | 45% smooth brushed base + 55% forged plate with crisp `1px` top-left catch-edge & restrained rivets (no salt-and-pepper noise) | `0.24` | `0.56` | `0.36` | `0.038` |
| **Timber & Oak** (`Quarterdeck oak`, `Fresh/Shaded/Keel oak`) | Staggered plank lengths, warm grain, recessed plank grooves (matte contrast against satin metal) | `0.00` | `0.84` | `0.10` | `0.035` |
| **Energy Bus & Gauges** (`Guide crystal`, `Sight markings`) | `Guide crystal`: 100% pure cyan-to-white core (`Emission = 1.45`, zero dark border rows eating narrow strip UVs). `Sight markings`: toned down (`0.55×`) recessed glass scale. | — | — | — | — |

### Structural & Effects Invariants
- **Sealable Ordnance Covers:** Never shrink hinged VLS missile launcher blast doors (`Blast door*`) below full cell width/height; every cover must plausibly swing shut to seal its launcher tube.
- **Curved 3D Hex-Tile Shield Ripples:** Drive missile impact flash directly on `MAT Grid` via distance from exact `Strike` coordinates with tight radius (`~3.4m`) and restrained opacity boost (`+0.22`) so only the 2–3 struck hex cells flare hot white-cyan without forming an opaque white web over ship propellers or bow details.
- **Class Differentiation:** Differentiate capital ship tiers structurally (e.g., Battleship armored Fire-Control Conning Bridge + optical rangefinder cleared inside the shield sphere + heavier armored secondary chase turrets) rather than widening one identical hull.
