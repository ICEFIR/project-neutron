#!/usr/bin/env python3
"""Run multiple `just` verification gates in parallel and record immutable `.rc` + `.log` evidence.

Adapted from `platinumlogic/scripts/gates.py` for local-first Project Neutron verification (D-011).

    python3 scripts/gates.py docs-check workflow-test sim-test sim-soak mod-build
    python3 scripts/gates.py --status
"""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import re
import shlex
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def git_head(root: Path) -> str:
    res = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "HEAD"],
        capture_output=True,
        text=True,
        check=False,
    )
    return res.stdout.strip() if res.returncode == 0 and res.stdout.strip() else "no-commit"


def task_key(spec: str) -> str:
    words = shlex.split(spec)
    if not words:
        raise ValueError("empty task spec")
    name = re.sub(r"[^A-Za-z0-9._-]", "_", words[0])
    if len(words) == 1:
        return name
    digest = hashlib.sha256(shlex.join(words).encode()).hexdigest()[:8]
    return f"{name}-{digest}"


def gate_dir(root: Path, head: str | None = None) -> Path:
    return root / ".agent-tmp" / "gates" / (head or git_head(root))


def next_attempt(directory: Path, key: str) -> int:
    latest_file = directory / f"{key}.latest"
    if latest_file.exists():
        try:
            return int(latest_file.read_text().strip()) + 1
        except ValueError:
            pass
    return 1


def write_atomically(path: Path, text: str) -> None:
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text)
    tmp.replace(path)


def run_one(root: Path, directory: Path, spec: str) -> dict:
    key = task_key(spec)
    attempt = next_attempt(directory, key)
    words = shlex.split(spec)
    log_path = directory / f"{key}.{attempt}.log"
    rc_path = directory / f"{key}.{attempt}.rc"

    write_atomically(directory / f"{key}.latest", f"{attempt}\n")
    write_atomically(
        directory / f"{key}.cmd",
        json.dumps({"spec": spec, "words": words, "attempt": attempt}) + "\n",
    )

    started = time.monotonic()
    with log_path.open("w", encoding="utf-8") as log:
        proc = subprocess.run(
            ["just", *words],
            cwd=str(root),
            stdout=log,
            stderr=subprocess.STDOUT,
            check=False,
        )
    elapsed = time.monotonic() - started
    write_atomically(rc_path, f"{proc.returncode}\n")
    return {
        "key": key,
        "spec": spec,
        "attempt": attempt,
        "rc": proc.returncode,
        "elapsed": elapsed,
        "log": str(log_path.relative_to(root)),
        "rc_file": str(rc_path.relative_to(root)),
    }


def latest_results(root: Path, directory: Path, tasks: list[str] | None = None) -> list[dict]:
    if not directory.is_dir():
        return []
    keys = [task_key(t) for t in tasks] if tasks else sorted(
        p.name.removesuffix(".latest") for p in directory.glob("*.latest")
    )
    rows: list[dict] = []
    for key in keys:
        latest_file = directory / f"{key}.latest"
        if not latest_file.exists():
            rows.append({"key": key, "spec": key, "attempt": 0, "rc": None, "log": "", "rc_file": ""})
            continue
        try:
            attempt = int(latest_file.read_text().strip())
        except (OSError, ValueError):
            rows.append({"key": key, "spec": key, "attempt": 0, "rc": None, "log": "", "rc_file": ""})
            continue
        cmd_file = directory / f"{key}.cmd"
        spec = json.loads(cmd_file.read_text()).get("spec", key) if cmd_file.exists() else key
        rc_path = directory / f"{key}.{attempt}.rc"
        log_path = directory / f"{key}.{attempt}.log"
        rc: int | None = None
        if rc_path.exists():
            try:
                rc = int(rc_path.read_text().strip())
            except ValueError:
                rc = None
        rows.append(
            {
                "key": key,
                "spec": spec,
                "attempt": attempt,
                "rc": rc,
                "log": str(log_path.relative_to(root)) if log_path.exists() else "",
                "rc_file": str(rc_path.relative_to(root)) if rc_path.exists() else "",
            }
        )
    return rows


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--status", action="store_true", help="show latest gate results at HEAD without rerunning")
    parser.add_argument("--max-workers", type=int, default=4)
    parser.add_argument("tasks", nargs="*", help="just recipe specs (e.g. docs-check sim-test mod-build)")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    head = git_head(root)
    directory = gate_dir(root, head)

    if args.status:
        rows = latest_results(root, directory, args.tasks or None)
        if not rows:
            print(f"gates: no runs recorded at HEAD {head[:12]}")
            return 1
        failed = 0
        print(f"gates: status at HEAD {head[:12]} ({directory.relative_to(root)})")
        for r in rows:
            state = "PASS" if r["rc"] == 0 else ("PENDING/LOST" if r["rc"] is None else f"FAIL({r['rc']})")
            if r["rc"] != 0:
                failed += 1
            print(f"  {state:12} {r['spec']:20} {r['rc_file'] or '-'}  {r['log'] or '-'}")
        return 1 if failed else 0

    if not args.tasks:
        parser.error("provide at least one task or --status")

    seen_keys: set[str] = set()
    for spec in args.tasks:
        k = task_key(spec)
        if k in seen_keys:
            parser.error(f"duplicate task key `{k}` in gate list")
        seen_keys.add(k)

    directory.mkdir(parents=True, exist_ok=True)
    print(f"gates: running {len(args.tasks)} task(s) at HEAD {head[:12]} -> {directory.relative_to(root)}")

    results: list[dict] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(args.max_workers, len(args.tasks))) as pool:
        futures = {pool.submit(run_one, root, directory, spec): spec for spec in args.tasks}
        for fut in concurrent.futures.as_completed(futures):
            r = fut.result()
            results.append(r)
            mark = "PASS" if r["rc"] == 0 else f"FAIL({r['rc']})"
            print(f"  [{mark}] {r['spec']} ({r['elapsed']:.2f}s) -> {r['log']}", flush=True)

    by_spec = {r["spec"]: r for r in results}
    ordered = [by_spec[s] for s in args.tasks]
    failed = [r for r in ordered if r["rc"] != 0]

    print("\nSummary:")
    for r in ordered:
        mark = "PASS" if r["rc"] == 0 else f"FAIL({r['rc']})"
        print(f"  {mark:10} {r['spec']:20} rc={r['rc_file']} log={r['log']}")
    print(f"gates: {len(ordered) - len(failed)}/{len(ordered)} passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
