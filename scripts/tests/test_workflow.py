#!/usr/bin/env python3
"""Unit tests for Project Neutron's verification loop tooling (`gates.py`, `verify-loop.py`, `docs-check.py`)."""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent
ROOT_DIR = SCRIPTS_DIR.parent


def run_cmd(cmd: list[str], cwd: Path) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True, check=False)


class WorkflowToolingTests(unittest.TestCase):
    def _init_temp_repo(self, tmp: Path) -> Path:
        run_cmd(["git", "init", "-b", "main"], tmp)
        run_cmd(["git", "config", "user.email", "test@example.com"], tmp)
        run_cmd(["git", "config", "user.name", "Test"], tmp)
        (tmp / ".gitignore").write_text(".agent-tmp/\n", encoding="utf-8")
        (tmp / "justfile").write_text(
            "ok-task:\n    @echo ok\n\nfail-task:\n    @echo boom; exit 2\n",
            encoding="utf-8",
        )
        (tmp / "app.txt").write_text("v1\n", encoding="utf-8")
        run_cmd(["git", "add", "."], tmp)
        run_cmd(["git", "commit", "-m", "init"], tmp)
        return tmp

    def test_gates_records_pass_fail_and_status(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            repo = self._init_temp_repo(Path(td))

            ok = run_cmd([sys.executable, str(SCRIPTS_DIR / "gates.py"), "--root", str(repo), "ok-task"], repo)
            self.assertEqual(ok.returncode, 0, ok.stdout + ok.stderr)

            status_ok = run_cmd(
                [sys.executable, str(SCRIPTS_DIR / "gates.py"), "--root", str(repo), "--status", "ok-task"], repo
            )
            self.assertEqual(status_ok.returncode, 0, status_ok.stdout)

            fail = run_cmd(
                [sys.executable, str(SCRIPTS_DIR / "gates.py"), "--root", str(repo), "ok-task", "fail-task"], repo
            )
            self.assertEqual(fail.returncode, 1, fail.stdout)
            self.assertIn("1/2 passed", fail.stdout)

            # Duplicate task keys must be rejected upfront to avoid racing on the same log/rc files.
            dup = run_cmd(
                [sys.executable, str(SCRIPTS_DIR / "gates.py"), "--root", str(repo), "ok-task", "ok-task"], repo
            )
            self.assertNotEqual(dup.returncode, 0)
            self.assertIn("duplicate task key", dup.stderr)

    def test_verify_loop_rejects_docs_only_on_code_and_uses_merge_base(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            repo = self._init_temp_repo(Path(td))
            # Create a feature branch before main advances.
            run_cmd(["git", "checkout", "-b", "wip/feature"], repo)
            (repo / "feature.txt").write_text("feat\n", encoding="utf-8")
            run_cmd(["git", "add", "feature.txt"], repo)
            run_cmd(["git", "commit", "-m", "feat: branch work"], repo)
            rid_before = run_cmd(
                [sys.executable, str(SCRIPTS_DIR / "verify-loop.py"), "--root", str(repo), "review-id", "--base", "main"],
                repo,
            )
            pid_before = [ln.split(":", 1)[1].strip() for ln in rid_before.stdout.splitlines() if ln.startswith("patch-id:")][0]

            # Advance main independently; feature patch-id must stay identical via merge-base.
            run_cmd(["git", "checkout", "main"], repo)
            (repo / "main_only.txt").write_text("main\n", encoding="utf-8")
            run_cmd(["git", "add", "main_only.txt"], repo)
            run_cmd(["git", "commit", "-m", "chore: advance main"], repo)
            run_cmd(["git", "checkout", "wip/feature"], repo)

            rid_after = run_cmd(
                [sys.executable, str(SCRIPTS_DIR / "verify-loop.py"), "--root", str(repo), "review-id", "--base", "main"],
                repo,
            )
            pid_after = [ln.split(":", 1)[1].strip() for ln in rid_after.stdout.splitlines() if ln.startswith("patch-id:")][0]
            self.assertEqual(pid_before, pid_after)

            # Passing --docs-only when code changed must fail.
            g = run_cmd([sys.executable, str(SCRIPTS_DIR / "gates.py"), "--root", str(repo), "ok-task"], repo)
            self.assertEqual(g.returncode, 0, g.stdout + g.stderr)
            bypass = run_cmd(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "verify-loop.py"),
                    "--root",
                    str(repo),
                    "verify-patch",
                    "--base",
                    "main",
                    "--docs-only",
                    "--gates",
                    "ok-task",
                ],
                repo,
            )
            self.assertEqual(bypass.returncode, 1)
            self.assertIn("--docs-only rejected", bypass.stdout)

    def test_verify_loop_requires_green_gates_and_ready_review(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            repo = self._init_temp_repo(Path(td))
            # Create a second commit with code changes so base HEAD~1 has a real code diff.
            (repo / "app.txt").write_text("v2\n", encoding="utf-8")
            run_cmd(["git", "add", "app.txt"], repo)
            run_cmd(["git", "commit", "-m", "feat: change app"], repo)

            # Fails before gates & review exist.
            pre = run_cmd(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "verify-loop.py"),
                    "--root",
                    str(repo),
                    "verify-patch",
                    "--base",
                    "HEAD~1",
                    "--gates",
                    "ok-task",
                ],
                repo,
            )
            self.assertEqual(pre.returncode, 1)
            self.assertIn("has no recorded result", pre.stdout)
            self.assertIn("missing review record", pre.stdout)

            # Run gate.
            g = run_cmd([sys.executable, str(SCRIPTS_DIR / "gates.py"), "--root", str(repo), "ok-task"], repo)
            self.assertEqual(g.returncode, 0, g.stdout + g.stderr)

            # Compute review-id.
            rid = run_cmd(
                [sys.executable, str(SCRIPTS_DIR / "verify-loop.py"), "--root", str(repo), "review-id", "--base", "HEAD~1"],
                repo,
            )
            self.assertEqual(rid.returncode, 0, rid.stdout + rid.stderr)
            patch_id = [ln.split(":", 1)[1].strip() for ln in rid.stdout.splitlines() if ln.startswith("patch-id:")][0]
            review_file = repo / ".agent-tmp" / "reviews" / f"{patch_id}.md"

            # Not ready must still fail.
            review_file.write_text("Found 1 bug.\nVerdict: not ready\n", encoding="utf-8")
            not_ready = run_cmd(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "verify-loop.py"),
                    "--root",
                    str(repo),
                    "verify-patch",
                    "--base",
                    "HEAD~1",
                    "--gates",
                    "ok-task",
                ],
                repo,
            )
            self.assertEqual(not_ready.returncode, 1)
            self.assertIn("Verdict: not ready", not_ready.stdout)

            # Ready must pass.
            review_file.write_text("All checks verified.\nVerdict: ready\n", encoding="utf-8")
            ready = run_cmd(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "verify-loop.py"),
                    "--root",
                    str(repo),
                    "verify-patch",
                    "--base",
                    "HEAD~1",
                    "--gates",
                    "ok-task",
                ],
                repo,
            )
            self.assertEqual(ready.returncode, 0, ready.stdout + ready.stderr)
            self.assertIn("OK:", ready.stdout)

    def test_docs_check_passes_on_real_repo(self) -> None:
        res = run_cmd([sys.executable, str(SCRIPTS_DIR / "docs-check.py")], ROOT_DIR)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

    def test_assets_check_passes_on_real_repo(self) -> None:
        res = run_cmd([sys.executable, str(SCRIPTS_DIR / "generate_assets.py"), "--check"], ROOT_DIR)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

    def test_lfs_write_credentials_masks_secret_and_sets_0600(self) -> None:
        import importlib.util
        import stat

        spec = importlib.util.spec_from_file_location(
            "write_credentials", SCRIPTS_DIR / "lfs" / "write_credentials.py"
        )
        assert spec and spec.loader
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            netrc = root / ".netrc"
            netrc.write_text(
                "machine\tother.example.com\n  login keepme\n  password keeppass\n\n"
                "machine\tlfs.projectneutron.example.com\n  login olduser\n  password oldpass\n\n"
                "default\n  login anon\n  password anon\n",
                encoding="utf-8",
            )
            lfsconfig = root / ".lfsconfig"
            secret_val = "SUPER_SECRET_R2_UPLOAD_TOKEN_7890"
            msg = mod.apply_outputs(
                {
                    "lfsEndpointUrl": "https://lfs.projectneutron.example.com/",
                    "lfsUploadUser": "neutron-lfs",
                    "lfsUploadToken": secret_val,
                },
                netrc,
                lfsconfig,
            )
            self.assertNotIn(secret_val, msg)
            self.assertIn("...7890", msg)
            self.assertEqual(stat.S_IMODE(netrc.stat().st_mode), 0o600)
            netrc_text = netrc.read_text(encoding="utf-8")
            self.assertIn("machine\tother.example.com", netrc_text)
            self.assertNotIn("oldpass", netrc_text)
            self.assertEqual(netrc_text.count("lfs.projectneutron.example.com"), 1)
            self.assertIn(secret_val, netrc_text)
            # Target machine entry must stay ordered before any `default` stanza.
            self.assertLess(netrc_text.index("machine lfs.projectneutron.example.com"), netrc_text.index("default"))

            # Short tokens (<12 chars) must be completely masked.
            short_msg = mod.apply_outputs(
                {
                    "lfsEndpointUrl": "https://lfs.projectneutron.example.com",
                    "lfsUploadToken": "abcd",
                },
                netrc,
                lfsconfig,
            )
            self.assertNotIn("abcd", short_msg)
            self.assertIn("...****", short_msg)

            cfg_text = lfsconfig.read_text(encoding="utf-8")
            self.assertNotIn(secret_val, cfg_text)
            self.assertIn("url = https://lfs.projectneutron.example.com", cfg_text)

            # Reject insecure http:// URLs, embedded credentials (without echoing them), query/comment chars, and whitespace.
            for bad_url in (
                "http://lfs.projectneutron.example.com",
                "http://user:LEAKED_SECRET@lfs.projectneutron.example.com",
                "https://@lfs.projectneutron.example.com",
                "https://lfs.projectneutron.example.com?foo=bar",
                "https://lfs.projectneutron.example.com#frag",
                "https://lfs.projectneutron.example.com;comment",
                "https://lfs.projectneutron.example.com\nevil",
            ):
                with self.assertRaises(ValueError) as ctx:
                    mod.apply_outputs(
                        {"lfsEndpointUrl": bad_url, "lfsUploadToken": "tok_1234567890"},
                        netrc,
                        lfsconfig,
                    )
                self.assertNotIn("LEAKED_SECRET", str(ctx.exception))

            # Reject whitespace / newline stanza injection on login and token.
            for bad_user, bad_tok in (
                ("user\nmachine evil.com", "tok_1234567890"),
                ("user with space", "tok_1234567890"),
                ("neutron-lfs", "tok with space"),
                ("neutron-lfs", "tok\n  password injected"),
            ):
                with self.assertRaises(ValueError):
                    mod.apply_outputs(
                        {
                            "lfsEndpointUrl": "https://lfs.projectneutron.example.com",
                            "lfsUploadUser": bad_user,
                            "lfsUploadToken": bad_tok,
                        },
                        netrc,
                        lfsconfig,
                    )


if __name__ == "__main__":
    unittest.main()
