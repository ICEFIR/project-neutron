#!/usr/bin/env python3
"""
Generate the permanent, bookmarked Before / After visual comparison page:
  docs/assets/concept/latest-compare.html

Reads `docs/assets/concept/compare-manifest.json`, refreshes lightweight JPEG comparison assets
under `docs/assets/concept/compare/`, and writes a self-contained HTML page with:
- Interactive Before <-> Latest AND Concept <-> Latest drag-wipe sliders
- Side-by-side vs Wipe mode toggle
- Paired 3x assembly and 10x pixel-art detail crops
- Latest pass timestamp, git revision, PBR targets, and changelog

Run `just compare-page` after any render pass and hit Refresh (F5) in your browser!
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw

REPO_ROOT = Path(__file__).resolve().parent.parent


def git_short_rev() -> str:
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=REPO_ROOT,
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
        return out or "working-tree"
    except Exception:
        return "working-tree"


def ensure_jpeg(src: Path, dst: Path, quality: int = 92) -> None:
    if not src.exists():
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists() and dst.stat().st_mtime >= src.stat().st_mtime:
        return
    im = Image.open(src).convert("RGB")
    im.save(dst, format="JPEG", quality=quality, optimize=True)


def crop_grid(img: Image.Image, box1344: list[int]) -> Image.Image:
    w, h = img.size
    sx, sy = w / 1344.0, h / 756.0
    x0, y0, x1, y1 = box1344
    return img.crop(
        (
            int(round(x0 * sx)),
            int(round(y0 * sy)),
            int(round(x1 * sx)),
            int(round(y1 * sy)),
        )
    )


def make_3up_crop(
    concept_img: Image.Image,
    before_img: Image.Image,
    latest_img: Image.Image,
    box1344: list[int],
    labels: tuple[str, str, str],
    out_path: Path,
    detail: bool,
) -> None:
    resample = Image.NEAREST if detail else Image.LANCZOS
    target_w = 520
    pad, hdr = 10, 26
    c0 = crop_grid(concept_img, box1344)
    c1 = crop_grid(before_img, box1344)
    c2 = crop_grid(latest_img, box1344)
    target_h = int(round(c0.height * (target_w / max(1, c0.width))))
    canvas = Image.new("RGB", (target_w * 3 + pad * 4, target_h + hdr + pad * 2), (18, 21, 28))
    draw = ImageDraw.Draw(canvas)
    for idx, (im, lbl) in enumerate(zip((c0, c1, c2), labels)):
        x = pad + idx * (target_w + pad)
        canvas.paste(im.resize((target_w, target_h), resample), (x, hdr + pad))
        draw.text((x + 6, 6), lbl, fill=(244, 214, 128))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(out_path, format="JPEG", quality=92, optimize=True)


def rel_from_html(html_dir: Path, path_str: str) -> str:
    return os.path.relpath(REPO_ROOT / path_str, html_dir).replace(os.sep, "/")


def build_page(manifest_path: Path, out_html: Path) -> None:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    html_dir = out_html.parent
    compare_dir = html_dir / "compare"
    compare_dir.mkdir(parents=True, exist_ok=True)

    now_str = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    rev = git_short_rev()

    sections_html: list[str] = []
    nav_links: list[str] = []

    for scene in manifest.get("scenes", []):
        sid = scene["id"]
        sname = scene["name"]
        nav_links.append(f'<a href="#{html.escape(sid)}">{html.escape(sname)}</a>')

        # Refresh before & latest JPEGs if newer source PNGs exist locally
        if scene.get("before_source"):
            ensure_jpeg(REPO_ROOT / scene["before_source"], REPO_ROOT / scene["before"], quality=92)
        if scene.get("latest_source"):
            ensure_jpeg(REPO_ROOT / scene["latest_source"], REPO_ROOT / scene["latest"], quality=94)

        concept_p = REPO_ROOT / scene["concept"]
        before_p = REPO_ROOT / scene["before"]
        latest_p = REPO_ROOT / scene["latest"]

        concept_rel = rel_from_html(html_dir, scene["concept"])
        before_rel = rel_from_html(html_dir, scene["before"])
        latest_rel = rel_from_html(html_dir, scene["latest"])

        crop_cards: list[str] = []
        if concept_p.exists() and before_p.exists() and latest_p.exists():
            c_im = Image.open(concept_p).convert("RGB")
            b_im = Image.open(before_p).convert("RGB")
            l_im = Image.open(latest_p).convert("RGB")
            labels = ("CONCEPT", scene.get("before_label", "BEFORE"), scene.get("latest_label", "LATEST"))
            for crop in scene.get("crops", []):
                cid = crop["id"]
                crop_out = compare_dir / f"{sid}-{cid}.jpg"
                make_3up_crop(
                    c_im, b_im, l_im,
                    crop["box1344"],
                    labels,
                    crop_out,
                    bool(crop.get("detail", False)),
                )
                crop_rel = os.path.relpath(crop_out, html_dir).replace(os.sep, "/")
                pixel_cls = " pixelated" if crop.get("detail") else ""
                crop_cards.append(
                    f"""<figure class="crop-card">
  <figcaption>{html.escape(crop["title"])}</figcaption>
  <img class="{pixel_cls.strip()}" src="{html.escape(crop_rel)}" alt="{html.escape(crop["title"])}" loading="lazy" />
</figure>"""
                )

        changes_li = "\n".join(
            f"<li>{html.escape(item)}</li>" for item in scene.get("changes", [])
        )

        sections_html.append(
            f"""<section class="scene" id="{html.escape(sid)}">
  <div class="scene-head">
    <div>
      <h2>{html.escape(sname)}</h2>
      <p class="sub">{html.escape(scene.get("subtitle", ""))}</p>
    </div>
    <div class="controls" data-controls="{html.escape(sid)}">
      <button type="button" class="btn active" data-left-mode="before">Left: Before</button>
      <button type="button" class="btn" data-left-mode="concept">Left: Concept</button>
      <button type="button" class="btn" data-layout-mode="side">Side-by-Side</button>
    </div>
  </div>

  <div class="viewer wipe" data-viewer="{html.escape(sid)}"
       data-before="{html.escape(before_rel)}"
       data-concept="{html.escape(concept_rel)}"
       data-before-label="{html.escape(scene.get("before_label", "BEFORE"))}"
       data-concept-label="{html.escape(f'CONCEPT ({Path(scene["concept"]).name})')}">
    <div class="slider-wrap">
      <img class="img-left" src="{html.escape(before_rel)}" alt="{html.escape(sname)} Before" />
      <img class="img-right" src="{html.escape(latest_rel)}" alt="{html.escape(sname)} Latest" />
      <div class="slider-bar"></div>
      <span class="badge left">{html.escape(scene.get("before_label", "BEFORE"))}</span>
      <span class="badge right">{html.escape(scene.get("latest_label", "LATEST"))}</span>
      <input class="slider-input" type="range" min="0" max="100" value="50" aria-label="Before and after wipe slider" />
    </div>
    <div class="side-wrap">
      <figure><figcaption class="side-left-cap">{html.escape(scene.get("before_label", "BEFORE"))}</figcaption><img class="side-left" src="{html.escape(before_rel)}" alt="Left comparison" /></figure>
      <figure><figcaption>{html.escape(scene.get("latest_label", "LATEST"))}</figcaption><img src="{html.escape(latest_rel)}" alt="Latest render" /></figure>
    </div>
  </div>

  <details open class="changes">
    <summary>What changed in this pass</summary>
    <ul>{changes_li}</ul>
  </details>

  <div class="crops">
    {"".join(crop_cards)}
  </div>
</section>"""
        )

    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{html.escape(manifest.get("title", "Project Neutron — Latest Comparison"))}</title>
<style>
  :root {{
    --bg: #0f1219; --panel: #161b26; --border: #2a3346;
    --text: #e7ecf5; --muted: #98abc2; --gold: #f4d378; --cyan: #72e6ff; --green: #7ef2a6;
  }}
  * {{ box-sizing: border-box; }}
  body {{ background: var(--bg); color: var(--text); font-family: system-ui, -apple-system, sans-serif; margin: 0 auto; max-width: 1520px; padding: 24px 18px 64px; }}
  header {{ background: var(--panel); border: 1px solid var(--border); border-radius: 10px; padding: 18px 22px; margin-bottom: 24px; }}
  h1 {{ margin: 0 0 6px; color: var(--gold); font-size: 24px; }}
  h2 {{ margin: 0 0 4px; color: var(--gold); font-size: 20px; }}
  .meta {{ color: var(--cyan); font-size: 13px; font-family: ui-monospace, monospace; margin-bottom: 8px; }}
  .spec {{ color: var(--muted); font-size: 13px; margin: 0 0 12px; }}
  nav {{ display: flex; flex-wrap: wrap; gap: 10px; }}
  nav a {{ color: var(--text); text-decoration: none; background: #1e2534; border: 1px solid var(--border); border-radius: 6px; padding: 6px 12px; font-size: 13px; }}
  nav a:hover {{ border-color: var(--gold); color: var(--gold); }}
  .scene {{ background: var(--panel); border: 1px solid var(--border); border-radius: 10px; padding: 18px 20px; margin-bottom: 28px; }}
  .scene-head {{ display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 12px; margin-bottom: 14px; }}
  .sub {{ margin: 0; color: var(--muted); font-size: 13px; }}
  .controls {{ display: flex; flex-wrap: wrap; gap: 8px; }}
  .btn {{ background: #1f2737; color: var(--text); border: 1px solid var(--border); border-radius: 6px; padding: 6px 12px; font-size: 13px; cursor: pointer; }}
  .btn.active {{ border-color: var(--gold); color: var(--gold); background: #292c25; }}
  .slider-wrap {{ position: relative; width: 100%; aspect-ratio: 16 / 9; overflow: hidden; border: 1px solid var(--border); border-radius: 8px; user-select: none; background: #090b10; }}
  .slider-wrap img {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; pointer-events: none; }}
  .slider-wrap .img-right {{ clip-path: inset(0 0 0 50%); }}
  .slider-bar {{ position: absolute; top: 0; bottom: 0; left: 50%; width: 3px; background: var(--gold); box-shadow: 0 0 10px #000; pointer-events: none; }}
  .slider-input {{ position: absolute; inset: 0; width: 100%; height: 100%; opacity: 0; cursor: ew-resize; margin: 0; }}
  .badge {{ position: absolute; top: 12px; padding: 5px 10px; background: rgba(12,15,22,0.84); border: 1px solid #3c475d; border-radius: 5px; font-size: 12px; font-weight: 600; pointer-events: none; }}
  .badge.left {{ left: 12px; color: #c7d5e8; }}
  .badge.right {{ right: 12px; color: var(--green); }}
  .side-wrap {{ display: none; grid-template-columns: 1fr 1fr; gap: 12px; }}
  .side-wrap figure {{ margin: 0; }}
  .side-wrap figcaption {{ font-size: 12px; color: var(--gold); margin-bottom: 6px; }}
  .side-wrap img {{ width: 100%; border: 1px solid var(--border); border-radius: 6px; display: block; }}
  .viewer.side .slider-wrap {{ display: none; }}
  .viewer.side .side-wrap {{ display: grid; }}
  .changes {{ margin: 14px 0 16px; padding: 10px 14px; background: #121722; border: 1px solid var(--border); border-radius: 6px; font-size: 13px; }}
  .changes summary {{ cursor: pointer; color: var(--gold); font-weight: 600; }}
  .changes ul {{ margin: 8px 0 2px 18px; padding: 0; color: #cbd6e6; line-height: 1.5; }}
  .crops {{ display: grid; grid-template-columns: 1fr; gap: 16px; }}
  .crop-card {{ margin: 0; background: #11151f; border: 1px solid var(--border); border-radius: 8px; padding: 10px; }}
  .crop-card figcaption {{ font-size: 13px; color: var(--cyan); margin-bottom: 8px; font-weight: 600; }}
  .crop-card img {{ width: 100%; border-radius: 4px; display: block; }}
  .pixelated {{ image-rendering: pixelated; }}
</style>
</head>
<body>
  <header>
    <h1>{html.escape(manifest.get("title", "Project Neutron — Latest Comparison"))}</h1>
    <div class="meta">{html.escape(manifest.get("pass_label", ""))} · Built {now_str} · git {html.escape(rev)} · Refresh with <code>just compare-page</code></div>
    <p class="spec">{html.escape(manifest.get("art_direction_summary", ""))}</p>
    <nav>{"".join(nav_links)}</nav>
  </header>

  {"".join(sections_html)}

  <script>
    document.querySelectorAll('.viewer').forEach(viewer => {{
      const sid = viewer.dataset.viewer;
      const controls = document.querySelector(`[data-controls="${{sid}}"]`);
      const input = viewer.querySelector('.slider-input');
      const rightImg = viewer.querySelector('.img-right');
      const bar = viewer.querySelector('.slider-bar');
      const leftImg = viewer.querySelector('.img-left');
      const sideLeft = viewer.querySelector('.side-left');
      const leftBadge = viewer.querySelector('.badge.left');
      const sideLeftCap = viewer.querySelector('.side-left-cap');

      const updateWipe = () => {{
        const v = input.value;
        rightImg.style.clipPath = `inset(0 0 0 ${{v}}%)`;
        bar.style.left = `${{v}}%`;
      }};
      input.addEventListener('input', updateWipe);
      updateWipe();

      controls.querySelectorAll('[data-left-mode]').forEach(btn => {{
        btn.addEventListener('click', () => {{
          const mode = btn.dataset.leftMode;
          const src = mode === 'concept' ? viewer.dataset.concept : viewer.dataset.before;
          const lbl = mode === 'concept' ? viewer.dataset.conceptLabel : viewer.dataset.beforeLabel;
          leftImg.src = src;
          sideLeft.src = src;
          leftBadge.textContent = lbl;
          sideLeftCap.textContent = lbl;
          controls.querySelectorAll('[data-left-mode]').forEach(b => b.classList.toggle('active', b === btn));
        }});
      }});

      const layoutBtn = controls.querySelector('[data-layout-mode]');
      layoutBtn.addEventListener('click', () => {{
        const isSide = viewer.classList.toggle('side');
        layoutBtn.classList.toggle('active', isSide);
        layoutBtn.textContent = isSide ? 'Wipe Slider' : 'Side-by-Side';
      }});
    }});
  </script>
</body>
</html>
"""
    out_html.write_text(page, encoding="utf-8")
    print(f"Wrote permanent comparison hub: {out_html.relative_to(REPO_ROOT)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build permanent latest-compare.html visual hub.")
    parser.add_argument(
        "--manifest",
        default="docs/assets/concept/compare-manifest.json",
        help="Path to comparison manifest JSON",
    )
    parser.add_argument(
        "--out",
        default="docs/assets/concept/latest-compare.html",
        help="Output HTML page path",
    )
    args = parser.parse_args()
    build_page(REPO_ROOT / args.manifest, REPO_ROOT / args.out)


if __name__ == "__main__":
    main()
