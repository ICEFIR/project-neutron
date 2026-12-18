#!/usr/bin/env python3
"""Configure local Cloudflare R2 Git LFS upload auth from private Pulumi stack outputs.

Reads `pulumi stack output --json --show-secrets` from stdin (produced by the private
`project-neutron-infra` Pulumi stack):
  - `lfsEndpointUrl`: public HTTPS URL of the Cloudflare Worker Git LFS Batch API
  - `lfsUploadUser`: HTTP Basic username for authenticated uploads (default: `neutron-lfs`)
  - `lfsUploadToken`: secret upload token written atomically to ~/.netrc (mode 0600, never printed)

Also writes `.lfsconfig` (public, non-secret `url = <lfsEndpointUrl>`) so anonymous
`git clone` / `git lfs pull` works automatically with standard `git-lfs` and $0 R2 egress.
"""
from __future__ import annotations

import json
import os
import pathlib
import sys
import tempfile
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parents[2]
LFSCONFIG = ROOT / ".lfsconfig"


def validate_lfs_url(url: str) -> tuple[str, str]:
    if not url or any(ch.isspace() for ch in url):
        raise ValueError("lfsEndpointUrl must be a non-empty HTTPS URL without whitespace")
    parsed = urllib.parse.urlparse(url)
    # Check credentials BEFORE any error message that could echo the URL.
    if parsed.username is not None or parsed.password is not None or "@" in parsed.netloc:
        raise ValueError("lfsEndpointUrl must not embed credentials")
    if parsed.scheme != "https" or not parsed.hostname:
        raise ValueError("lfsEndpointUrl must be an https:// URL with a hostname")
    if parsed.query or parsed.fragment or "#" in url or ";" in url:
        raise ValueError("lfsEndpointUrl must not contain query, fragment, or git-config comment delimiters")
    return url.rstrip("/"), parsed.hostname


def upsert_netrc_entry(netrc_path: pathlib.Path, host: str, login: str, password: str) -> None:
    if any(not val or any(ch.isspace() for ch in val) for val in (host, login, password)):
        raise ValueError("netrc host, login, and password must be non-empty and contain no whitespace")

    before_default: list[str] = []
    default_tail: list[str] = []
    if netrc_path.exists():
        raw = netrc_path.read_text(encoding="utf-8").splitlines()
        skip = False
        in_default = False
        for line in raw:
            parts = line.strip().split()
            if parts and parts[0] == "machine":
                skip = len(parts) >= 2 and parts[1] == host
            elif parts and parts[0] == "default":
                skip = False
                in_default = True
            if skip:
                continue
            if in_default:
                default_tail.append(line)
            else:
                before_default.append(line)

    while before_default and before_default[-1] == "":
        before_default.pop()
    while default_tail and default_tail[0] == "":
        default_tail.pop(0)
    while default_tail and default_tail[-1] == "":
        default_tail.pop()

    block = [
        f"machine {host}",
        f"  login {login}",
        f"  password {password}",
    ]
    sections: list[str] = []
    if before_default:
        sections.append("\n".join(before_default))
    sections.append("\n".join(block))
    if default_tail:
        sections.append("\n".join(default_tail))
    new_content = "\n\n".join(sections) + "\n"

    netrc_path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_str = tempfile.mkstemp(dir=netrc_path.parent, prefix=f".{netrc_path.name}.")
    tmp = pathlib.Path(tmp_str)
    try:
        try:
            os.fchmod(fd, 0o600)
        except Exception:
            os.close(fd)
            raise
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(new_content)
        os.replace(tmp, netrc_path)
        os.chmod(netrc_path, 0o600)
    except Exception:
        try:
            tmp.unlink()
        except OSError:
            pass
        raise


def apply_outputs(
    outputs: dict[str, object],
    netrc_path: pathlib.Path,
    lfsconfig_path: pathlib.Path,
) -> str:
    url = outputs.get("lfsEndpointUrl")
    token = outputs.get("lfsUploadToken")
    user = outputs.get("lfsUploadUser") or "neutron-lfs"

    if not isinstance(url, str) or not isinstance(token, str) or not token:
        raise ValueError("stack outputs incomplete (expected lfsEndpointUrl and lfsUploadToken)")
    if not isinstance(user, str) or not user:
        raise ValueError("lfsUploadUser must be a non-empty string")

    clean_url, host = validate_lfs_url(url)
    upsert_netrc_entry(netrc_path, host, user, token)

    lfsconfig_path.write_text(
        "# Public Cloudflare R2 Git LFS endpoint (anonymous downloads, token-authenticated uploads).\n"
        "# Managed by `just lfs-credentials` against the private `project-neutron-infra` Pulumi stack.\n"
        "[lfs]\n"
        f"\turl = {clean_url}\n",
        encoding="utf-8",
    )

    suffix = token[-4:] if len(token) >= 12 else "****"
    return f"netrc entry [{host}] updated in {netrc_path} (token ...{suffix}); {lfsconfig_path.name} written"


def main() -> int:
    try:
        outputs = json.load(sys.stdin)
        if not isinstance(outputs, dict):
            raise ValueError("expected JSON object on stdin")
        netrc_env = os.environ.get("NETRC") or str(pathlib.Path.home() / ".netrc")
        msg = apply_outputs(outputs, pathlib.Path(netrc_env), LFSCONFIG)
        print(msg)
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
