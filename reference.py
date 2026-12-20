"""Check the reference snapshot and optionally package a local test fixture."""

import argparse
from pathlib import Path
import re
import tarfile
import tomllib


DIGESTS = {"sha256_darwin_arm64", "sha256_linux_x86_64"}
VERSION = r"(?:0|[1-9][0-9]*)"


def validate(config, release):
    if set(config) - {"template"} != {"workspace", "engine"}:
        raise ValueError("Expected workspace and engine sections")
    for section, keys in (("workspace", {"version"}), ("engine", {"version", *DIGESTS})):
        table = config[section]
        if not isinstance(table, dict) or set(table) != keys:
            raise ValueError(f"Expected {sorted(keys)} in [{section}]")
        version = table["version"]
        if not isinstance(version, str) or not re.fullmatch(r"\.".join([VERSION]*3), version):
            raise ValueError(f"Expected a stable X.Y.Z version in [{section}]")
    for key in sorted(DIGESTS):
        digest = config["engine"][key]
        if not release and digest == "UNRELEASED":
            continue
        if not isinstance(digest, str) or not re.fullmatch("[0-9a-f]{64}", digest):
            raise ValueError(f"Expected a lowercase SHA-256 digest for engine.{key}")


def snapshot():
    paths = [Path(name) for name in ("agent.toml", "AGENTS.md", "CLAUDE.md", "KIMI.md")]
    paths.extend(Path(".agents/rules") / f"{name}.md" for name in ("workflow", "kanban", "project"))
    paths.extend(Path(".agents/skills") / name / "SKILL.md" for name in ("workflow", "kanban"))
    for path in paths:
        if any(parent.is_symlink() for parent in path.parents) or path.is_symlink():
            raise ValueError(f"Symlink in {path}")
        if not path.is_file() or path.stat().st_mode & 0o111:
            raise ValueError(f"Expected a regular non-executable file at {path}")
    allowed = set(paths).union(parent for path in paths for parent in path.parents)
    for path in Path(".agents").rglob("*"):
        if path not in allowed:
            raise ValueError(f"Unexpected reference path {path}")
    return paths


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release", action="store_true")
    parser.add_argument("--package", type=Path)
    args = parser.parse_args()
    paths = snapshot()
    validate(tomllib.loads(Path("agent.toml").read_text(encoding="utf-8")), args.release)
    if args.package:
        with tarfile.open(args.package, "x") as archive:
            for path in paths:
                item = archive.gettarinfo(str(path))
                item.uid = item.gid = item.mtime = 0
                item.uname = item.gname = ""
                item.mode = 0o644
                with path.open("rb") as source:
                    archive.addfile(item, source)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        raise SystemExit(str(exc))
