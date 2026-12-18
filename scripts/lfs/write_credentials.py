#!/usr/bin/env python3
"""Write the LFS developer key from `pulumi stack output --json --show-secrets` (stdin)
into ~/.aws/credentials under [project-neutron-lfs], without ever printing the secret.

Also rewrites scripts/lfs/b2.env (non-secret: bucket, endpoint, region) from the outputs.
"""
from __future__ import annotations

import configparser
import json
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
B2_ENV = ROOT / "scripts" / "lfs" / "b2.env"
PROFILE = "project-neutron-lfs"


def apply_outputs(
    outputs: dict[str, object],
    creds_path: pathlib.Path,
    b2_env_path: pathlib.Path,
) -> str:
    key_id = outputs.get("lfsDevKeyId")
    secret = outputs.get("lfsDevKeySecret")
    bucket = outputs.get("lfsBucketName")
    endpoint = outputs.get("s3Endpoint")
    if not all(isinstance(v, str) and v for v in (key_id, secret, bucket, endpoint)):
        raise ValueError("stack outputs incomplete (run `just infra-up` first)")

    assert isinstance(key_id, str)
    assert isinstance(secret, str)
    assert isinstance(bucket, str)
    assert isinstance(endpoint, str)

    if not re.fullmatch(r"[a-zA-Z0-9-]{6,63}", bucket):
        raise ValueError(f"unexpected B2 bucket name: {bucket!r}")
    if any("\n" in v or "\r" in v for v in (key_id, secret, endpoint)):
        raise ValueError("stack outputs must not contain newlines")

    m = re.fullmatch(r"https://s3\.([a-z0-9-]+)\.backblazeb2\.com/?", endpoint)
    if not m:
        raise ValueError(f"unexpected S3 endpoint format: {endpoint}")
    region = m.group(1)

    creds_path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    parser = configparser.RawConfigParser()
    if creds_path.exists():
        parser.read(creds_path, encoding="utf-8")
    if not parser.has_section(PROFILE):
        parser.add_section(PROFILE)
    parser.set(PROFILE, "aws_access_key_id", key_id)
    parser.set(PROFILE, "aws_secret_access_key", secret)

    tmp = creds_path.with_suffix(creds_path.suffix + ".tmp")
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as fh:
        parser.write(fh)
    os.replace(tmp, creds_path)
    os.chmod(creds_path, 0o600)

    b2_env_path.parent.mkdir(parents=True, exist_ok=True)
    b2_env_path.write_text(
        "# Non-secret Git LFS storage settings (Backblaze B2, S3-compatible API).\n"
        "# Refreshed by `just lfs-credentials` from the `project-neutron-infra` stack outputs.\n"
        "# Credentials are NOT stored here: they come from the AWS credentials profile below.\n"
        f"S3_BUCKET={bucket}\n"
        f"AWS_S3_ENDPOINT={endpoint.rstrip('/')}\n"
        f"AWS_REGION={region}\n"
        f"PN_LFS_PROFILE={PROFILE}\n",
        encoding="utf-8",
    )
    suffix = key_id[-4:] if len(key_id) >= 4 else "****"
    return f"profile [{PROFILE}] updated in {creds_path} (key id ...{suffix}); {b2_env_path.name} written"


def main() -> int:
    try:
        outputs = json.load(sys.stdin)
        if not isinstance(outputs, dict):
            raise ValueError("expected JSON object on stdin")
        creds_path = pathlib.Path(
            os.environ.get("AWS_SHARED_CREDENTIALS_FILE", str(pathlib.Path.home() / ".aws" / "credentials"))
        )
        msg = apply_outputs(outputs, creds_path, B2_ENV)
        print(msg)
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
