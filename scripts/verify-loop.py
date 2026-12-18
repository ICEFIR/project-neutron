#!/usr/bin/env python3
"""Patch-ID review records and pre-push landing verification (adapted from `platinumlogic`, D-011).

    python3 scripts/verify-loop.py review-id [--base origin/main]
    python3 scripts/verify-loop.py verify-patch [--base origin/main] [--docs-only] [--gates ...]
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

from gates import gate_dir, git_head, latest_results, task_key

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_GATES = ("docs-check", "workflow-test", "assets-check", "sim-test", "sim-soak", "mod-build")


def git(root: Path, *args: str, stdin_text: str | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-C", str(root), *args],
        input=stdin_text,
        capture_output=True,
        text=True,
        check=False,
    )


def resolve_base(root: Path, requested: str) -> str:
    if git(root, "rev-parse", "--verify", requested).returncode == 0:
        return requested
    # Fallback for initial/local-only commits without remote tracking ref.
    if git(root, "rev-parse", "--verify", "HEAD~1").returncode == 0:
        return "HEAD~1"
    return git(root, "hash-object", "-t", "tree", "/dev/null").stdout.strip()


def compute_patch_id(root: Path, base: str) -> str | None:
    """Stable Git patch-id of non-markdown code changes since merge-base(`base`, `HEAD`)."""
    resolved = resolve_base(root, base)
    mb = git(root, "merge-base", resolved, "HEAD")
    diff_base = mb.stdout.strip() if mb.returncode == 0 and mb.stdout.strip() else resolved
    diff = git(root, "diff", f"{diff_base}..HEAD", "--", ".", ":!*.md")
    if diff.returncode != 0:
        raise RuntimeError(f"git diff failed: {diff.stderr.strip()}")
    if not diff.stdout.strip():
        return None
    pid = git(root, "patch-id", "--stable", stdin_text=diff.stdout)
    if pid.returncode != 0 or not pid.stdout.strip():
        raise RuntimeError(f"git patch-id failed: {pid.stderr.strip()}")
    return pid.stdout.strip().split()[0]


def review_record_ready(path: Path) -> tuple[bool, str]:
    if not path.is_file():
        return False, f"missing review record: {path}"
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if not lines:
        return False, f"empty review record: {path}"
    last = lines[-1]
    if last != "Verdict: ready":
        return False, f"review record ends with `{last}` (expected `Verdict: ready`)"
    return True, "ok"


def cmd_review_id(root: Path, base: str) -> int:
    head = git_head(root)
    patch_id = compute_patch_id(root, base)
    if patch_id is None:
        print("patch-id: docs-only (no non-markdown code changes since base)")
        return 0
    reviews_dir = root / ".agent-tmp" / "reviews"
    reviews_dir.mkdir(parents=True, exist_ok=True)
    record_path = reviews_dir / f"{patch_id}.md"
    commit_path = reviews_dir / f"{patch_id}.commit"
    commit_path.write_text(f"{head}\n", encoding="utf-8")
    print(f"patch-id: {patch_id}")
    print(f"head:     {head}")
    print(f"record:   {record_path.relative_to(root)}")
    return 0


def cmd_verify_patch(root: Path, base: str, docs_only: bool, required_gates: list[str], allow_dirty: bool) -> int:
    errors: list[str] = []
    if not allow_dirty:
        dirty = git(root, "status", "--porcelain").stdout.strip()
        if dirty:
            errors.append("working tree is dirty; commit or clean changes before verifying a push")

    head = git_head(root)
    gdir = gate_dir(root, head)
    rows = {r["key"]: r for r in latest_results(root, gdir, required_gates)}
    for spec in required_gates:
        key = task_key(spec)
        row = rows.get(key)
        if not row or row["rc"] is None:
            errors.append(f"gate `{spec}` has no recorded result at HEAD {head[:12]}; run `just gates {' '.join(required_gates)}`")
        elif row["rc"] != 0:
            errors.append(f"gate `{spec}` failed with rc={row['rc']} ({row['log']})")

    patch_id = compute_patch_id(root, base)
    if patch_id is not None:
        if docs_only:
            errors.append(
                f"--docs-only rejected: non-markdown changes exist (patch-id {patch_id}); obtain a review record"
            )
        else:
            record = root / ".agent-tmp" / "reviews" / f"{patch_id}.md"
            ok, reason = review_record_ready(record)
            if not ok:
                errors.append(f"review check failed ({reason}); obtain fresh-agent review ending `Verdict: ready`")

    if errors:
        for err in errors:
            print(f"FAIL: {err}")
        return 1

    label = "docs-only" if (patch_id is None or docs_only) else f"patch {patch_id}"
    print(f"OK: HEAD {head[:12]} verified ({label}; {len(required_gates)} green gates)")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=ROOT)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_id = sub.add_parser("review-id", help="print stable Git patch-id and review record path")
    p_id.add_argument("--base", default="origin/main")

    p_ver = sub.add_parser("verify-patch", help="verify green gates and review record at HEAD")
    p_ver.add_argument("--base", default="origin/main")
    p_ver.add_argument("--docs-only", action="store_true")
    p_ver.add_argument("--allow-dirty", action="store_true")
    p_ver.add_argument("--gates", default=",".join(DEFAULT_GATES))

    args = parser.parse_args(argv)
    root = args.root.resolve()
    if args.cmd == "review-id":
        return cmd_review_id(root, args.base)
    gates = [g.strip() for g in args.gates.split(",") if g.strip()]
    return cmd_verify_patch(root, args.base, args.docs_only, gates, args.allow_dirty)


if __name__ == "__main__":
    sys.exit(main())
