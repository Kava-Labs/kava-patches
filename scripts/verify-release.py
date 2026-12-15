#!/usr/bin/env python3
"""Replay each patch series and verify its reviewed and published trees."""
import argparse
import json
import subprocess
import tempfile
from pathlib import Path


def git(repo, *args):
    return subprocess.check_output(
        ["git", "-C", str(repo), *args], text=True
    ).strip()


def check(actual, expected, label):
    if actual != expected:
        raise SystemExit(f"{label}: expected {expected}, found {actual}")


def verify(directory, name, spec, local):
    patches = sorted((directory / name).glob("*.patch"))
    if not patches:
        raise SystemExit(f"Empty patch series for {name}")
    with tempfile.TemporaryDirectory() as tmp:
        git(tmp, "init", "--quiet")
        # A background Git maintenance process can outlive this scratch checkout.
        git(tmp, "config", "maintenance.auto", "false")
        fork = str(local / name) if local else spec["fork"]
        if "upstream" in spec:
            upstream = str(local / name) if local else spec["upstream"]
            base_ref = "refs/tags/" + spec["upstream_tag"]
        else:
            upstream = fork
            base_ref = spec["base"]
        git(tmp, "fetch", "--quiet", "--no-tags", "--depth=1", upstream, base_ref)
        check(git(tmp, "rev-parse", "FETCH_HEAD^{commit}"), spec["base"], name)
        git(tmp, "checkout", "--quiet", "--detach", spec["base"])
        for index, patch in enumerate(patches, 1):
            check(patch.name[:5], f"{index:04d}-", "patch order")
            git(tmp, "-c", "user.name=Patch replay", "-c", "user.email=replay@localhost",
                "-c", "commit.gpgSign=false", "am", "--quiet", "--no-3way",
                "--whitespace=nowarn", str(patch))
            expected = spec.get("checkpoints", {}).get(str(index))
            if expected:
                check(git(tmp, "rev-parse", "HEAD^{tree}"), expected, patch.name)
        result = git(tmp, "rev-parse", "HEAD^{tree}")
        check(result, spec["tree"], name)
        git(tmp, "fetch", "--quiet", "--no-tags", "--depth=1", fork, spec["review_commit"])
        check(result, git(tmp, "rev-parse", "FETCH_HEAD^{tree}"), name + " fork")
        if "upstream" in spec:
            tag = spec["release_tag"]
            git(tmp, "fetch", "--quiet", "--no-tags", "--depth=1", fork, "refs/tags/" + tag)
            check(git(tmp, "rev-parse", "FETCH_HEAD^{commit}"), spec["release_commit"], tag)
            check(git(tmp, "rev-parse", "FETCH_HEAD^{tree}"), result, tag)
            name = f"{name} {tag}"
        print(f"{name}: {len(patches)} patches reproduce {result}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("release", type=Path, help="directory containing series.json")
    parser.add_argument("--local", type=Path, help="parent directory of local fork clones")
    args = parser.parse_args()
    directory = args.release.resolve()
    local = args.local.resolve() if args.local else None
    for name, spec in json.loads((directory / "series.json").read_text()).items():
        verify(directory, name, spec, local)
