#!/usr/bin/env python3
"""Deterministically compile and deploy a persona's global AGENTS.md."""

from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import os
import re
import stat
import sys
import tempfile
from contextlib import contextmanager, nullcontext
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterator


FORMAT_VERSION = 2
MAX_OUTPUT_BYTES = 24 * 1024
PRODUCTION_PERSONAS = ("kaltsit", "muelsyse", "theresa", "closure", "amiya")
TEST_AGENTS = ("zoot",)
ALLOWED_AGENTS = PRODUCTION_PERSONAS + TEST_AGENTS
# Explicit source selection; missing inputs never select another mode.
STANDALONE_SOURCES = {"zoot": "AGENTS.md"}
SECTIONS = (
    ("对用户的认知", (("root", "USER.md"),)),
    ("身份与人格", (("agent", "SOUL.md"),)),
    ("人格团队", (("root", "TEAM.md"),)),
    ("所处环境", (("root", "ENVIRONMENT.md"),)),
    ("工作须知", (("root", "RULES.md"),)),
)
FORBIDDEN_LEGACY_PATTERNS = (
    re.compile(r"openclaw", re.IGNORECASE),
    re.compile(r"clawspace", re.IGNORECASE),
    re.compile(r"clawhub", re.IGNORECASE),
    re.compile(r"memoquasar", re.IGNORECASE),
    re.compile(r"\bmqe\b", re.IGNORECASE),
    re.compile(r"sessions_spawn", re.IGNORECASE),
)


class RefreshError(RuntimeError):
    pass


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def ensure_regular_source(path: Path) -> None:
    try:
        info = path.lstat()
    except FileNotFoundError as exc:
        raise RefreshError(f"missing canonical input: {path}") from exc
    if stat.S_ISLNK(info.st_mode) or not stat.S_ISREG(info.st_mode):
        raise RefreshError(f"canonical input must be a regular non-symlink file: {path}")
    if info.st_uid != os.getuid():
        raise RefreshError(f"canonical input is not owned by the current user: {path}")
    if info.st_mode & 0o022:
        raise RefreshError(f"canonical input is group/world writable: {path}")


def read_source_bytes(path: Path) -> bytes:
    ensure_regular_source(path)
    try:
        data = path.read_bytes()
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise RefreshError(f"canonical input is not valid UTF-8: {path}") from exc
    if "\x00" in text:
        raise RefreshError(f"canonical input contains a NUL byte: {path}")
    if not text.strip():
        raise RefreshError(f"canonical input is empty: {path}")
    return data


def strip_first_h1(text: str) -> str:
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if not line.strip():
            continue
        if line.startswith("# "):
            del lines[index]
        break
    return "\n".join(lines).strip()


def demote_markdown_headings(text: str) -> str:
    output: list[str] = []
    fence: str | None = None
    for line in text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            marker = stripped[:3]
            if fence is None:
                fence = marker
            elif fence == marker:
                fence = None
            output.append(line)
            continue
        if fence is None:
            match = re.match(r"^(\s*)(#{1,5})(\s+.*)$", line)
            if match:
                line = f"{match.group(1)}#{match.group(2)}{match.group(3)}"
        output.append(line)
    return "\n".join(output).strip()


def render(root: Path, agent: str) -> tuple[bytes, dict[str, str]]:
    agent_root = root / agent
    if agent_root.is_symlink() or not agent_root.is_dir():
        raise RefreshError(f"missing canonical agent directory: {agent_root}")

    source_hashes: dict[str, str] = {}
    if agent in STANDALONE_SOURCES:
        filename = STANDALONE_SOURCES[agent]
        rendered = read_source_bytes(agent_root / filename)
        source_hashes[filename] = sha256_bytes(rendered)
    else:
        sections: list[str] = []
        for title, inputs in SECTIONS:
            bodies: list[str] = []
            for scope, filename in inputs:
                path = root / filename if scope == "root" else agent_root / filename
                key = f"../{filename}" if scope == "root" else filename
                data = read_source_bytes(path)
                text = data.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")
                body = demote_markdown_headings(strip_first_h1(text))
                if not body:
                    raise RefreshError(f"canonical component has no body after title removal: {path}")
                bodies.append(body)
                source_hashes[key] = sha256_bytes(data)
            sections.append(f"## {title}\n\n" + "\n\n".join(bodies))
        rendered = ("\n\n".join(sections).rstrip() + "\n").encode("utf-8")
    if len(rendered) > MAX_OUTPUT_BYTES:
        raise RefreshError(
            f"compiled AGENTS.md is {len(rendered)} bytes; limit is {MAX_OUTPUT_BYTES}"
        )
    decoded = rendered.decode("utf-8")
    for pattern in FORBIDDEN_LEGACY_PATTERNS:
        if pattern.search(decoded):
            raise RefreshError(
                f"compiled AGENTS.md contains legacy pattern: {pattern.pattern}"
            )
    return rendered, source_hashes


def fsync_directory(path: Path) -> None:
    descriptor = os.open(path, os.O_RDONLY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def atomic_write(path: Path, data: bytes, mode: int = 0o600) -> None:
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    path.parent.chmod(0o700)
    if path.exists() and path.is_symlink():
        raise RefreshError(f"refusing to replace symlink: {path}")
    descriptor, temporary_name = tempfile.mkstemp(
        prefix=f".{path.name}.", suffix=".tmp", dir=path.parent
    )
    temporary_path = Path(temporary_name)
    try:
        os.fchmod(descriptor, mode)
        with os.fdopen(descriptor, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary_path, path)
        os.chmod(path, mode)
        fsync_directory(path.parent)
    finally:
        if temporary_path.exists():
            temporary_path.unlink()


def build_manifest(
    agent: str,
    rendered: bytes,
    source_hashes: dict[str, str],
    release_id: str,
) -> bytes:
    manifest = {
        "format_version": FORMAT_VERSION,
        "agent": agent,
        "source_mode": "standalone" if agent in STANDALONE_SOURCES else "composed",
        "release_id": release_id,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "compiled_sha256": sha256_bytes(rendered),
        "compiled_bytes": len(rendered),
        "sources_sha256": source_hashes,
    }
    return (json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode(
        "utf-8"
    )


def ensure_release(
    agent_root: Path,
    agent: str,
    rendered: bytes,
    source_hashes: dict[str, str],
) -> tuple[str, Path]:
    digest = sha256_bytes(rendered)
    releases_root = agent_root / "releases"
    releases_root.mkdir(mode=0o700, parents=True, exist_ok=True)
    releases_root.chmod(0o700)

    for candidate in releases_root.iterdir():
        release_file = candidate / "AGENTS.md"
        manifest_file = candidate / "manifest.json"
        if candidate.is_dir() and release_file.is_file() and manifest_file.is_file() and sha256_file(release_file) == digest:
            manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
            if (manifest.get("format_version") == FORMAT_VERSION
                    and manifest.get("sources_sha256") == source_hashes
                    and manifest.get("source_mode") == ("standalone" if agent in STANDALONE_SOURCES else "composed")):
                return candidate.name, candidate

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    release_id = f"{timestamp}-{digest[:12]}"
    release_root = releases_root / release_id
    release_root.mkdir(mode=0o700)
    atomic_write(release_root / "AGENTS.md", rendered)
    atomic_write(
        release_root / "manifest.json",
        build_manifest(agent, rendered, source_hashes, release_id),
    )
    fsync_directory(releases_root)
    return release_id, release_root


def update_compiled(agent_root: Path, rendered: bytes, release_root: Path) -> None:
    compiled_root = agent_root / "compiled"
    compiled_root.mkdir(mode=0o700, parents=True, exist_ok=True)
    compiled_root.chmod(0o700)
    atomic_write(compiled_root / "AGENTS.md", rendered)
    atomic_write(compiled_root / "manifest.json", (release_root / "manifest.json").read_bytes())


def validate_runtime_home(home: Path) -> None:
    if home.is_symlink() or not home.is_dir():
        raise RefreshError(f"production CODEX_HOME is not initialized: {home}")
    info = home.stat()
    if info.st_mode & 0o022:
        raise RefreshError(f"production CODEX_HOME is group/world writable: {home}")


def archive_untracked_runtime(
    agent_root: Path,
    runtime_target: Path,
    expected_digest: str,
) -> None:
    if not runtime_target.exists():
        return
    if runtime_target.is_symlink() or not runtime_target.is_file():
        raise RefreshError(f"runtime AGENTS.md must be a regular non-symlink file: {runtime_target}")
    current_digest = sha256_file(runtime_target)
    if current_digest == expected_digest:
        return
    releases_root = agent_root / "releases"
    for candidate in releases_root.iterdir():
        release_file = candidate / "AGENTS.md"
        if candidate.is_dir() and release_file.is_file() and sha256_file(release_file) == current_digest:
            return
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    archive_id = f"preexisting-{timestamp}-{current_digest[:12]}"
    archive_root = releases_root / archive_id
    archive_root.mkdir(mode=0o700)
    atomic_write(archive_root / "AGENTS.md", runtime_target.read_bytes())
    metadata = {
        "format_version": FORMAT_VERSION,
        "agent": agent_root.name,
        "release_id": archive_id,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "compiled_sha256": current_digest,
        "kind": "preexisting_runtime_backup",
    }
    atomic_write(
        archive_root / "manifest.json",
        (json.dumps(metadata, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode(
            "utf-8"
        ),
    )


@contextmanager
def refresh_lock(root: Path) -> Iterator[None]:
    lock_path = root / ".refresh.lock"
    descriptor = os.open(lock_path, os.O_CREAT | os.O_RDWR, 0o600)
    try:
        fcntl.flock(descriptor, fcntl.LOCK_EX)
        yield
    finally:
        fcntl.flock(descriptor, fcntl.LOCK_UN)
        os.close(descriptor)


def status_line(agent: str, status: str, rendered: bytes, release: str | None = None) -> None:
    fields = [
        f"agent={agent}",
        f"status={status}",
        f"bytes={len(rendered)}",
        f"sha256={sha256_bytes(rendered)[:12]}",
    ]
    if release:
        fields.append(f"release={release}")
    print(" ".join(fields))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Compile and deploy a protected agent's global AGENTS.md."
    )
    parser.add_argument("--agent", required=True, choices=ALLOWED_AGENTS)
    parser.add_argument("--homes-root", type=Path,
                        help="explicit runtime homes parent; required for staged deployment/check")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--dry-run", action="store_true", help="render and validate without writes")
    modes.add_argument(
        "--compile-only",
        action="store_true",
        help="update protected release/compiled files without deploying to CODEX_HOME",
    )
    modes.add_argument(
        "--check",
        action="store_true",
        help="verify canonical, compiled, and runtime hashes without writes",
    )
    return parser.parse_args()


def main() -> int:
    os.umask(0o077)
    args = parse_args()
    root = Path(__file__).resolve().parent
    agent_root = root / args.agent
    homes_root = args.homes_root or Path.home() / ".codex-homes"
    runtime_home = homes_root / args.agent
    runtime_target = runtime_home / "AGENTS.md"

    try:
        if (not args.dry_run and not args.compile_only and args.homes_root is None
                and root != (Path.home() / ".codex-agents").resolve()):
            raise RefreshError("staged deployment/check requires an explicit --homes-root")
        if not homes_root.is_absolute():
            raise RefreshError("--homes-root must be absolute")
        with nullcontext() if args.dry_run or args.check else refresh_lock(root):
            rendered, source_hashes = render(root, args.agent)
            digest = sha256_bytes(rendered)
            compiled_target = agent_root / "compiled" / "AGENTS.md"

            if args.dry_run:
                status_line(args.agent, "dry-run-ok", rendered)
                return 0

            if args.check:
                compiled_ok = (
                    compiled_target.is_file()
                    and not compiled_target.is_symlink()
                    and sha256_file(compiled_target) == digest
                )
                runtime_ok = (
                    runtime_target.is_file()
                    and not runtime_target.is_symlink()
                    and sha256_file(runtime_target) == digest
                )
                status = f"check compiled={'ok' if compiled_ok else 'mismatch'} runtime={'ok' if runtime_ok else 'mismatch'}"
                status_line(args.agent, status, rendered)
                return 0 if compiled_ok and runtime_ok else 1

            if not args.compile_only:
                validate_runtime_home(runtime_home)

            release_id, release_root = ensure_release(
                agent_root, args.agent, rendered, source_hashes
            )
            update_compiled(agent_root, rendered, release_root)

            if args.compile_only:
                status_line(args.agent, "compiled", rendered, release_id)
                return 0

            archive_untracked_runtime(agent_root, runtime_target, digest)
            atomic_write(runtime_target, rendered)
            if sha256_file(runtime_target) != digest:
                raise RefreshError("runtime deployment hash verification failed")
            status_line(args.agent, "updated", rendered, release_id)
            return 0
    except (OSError, ValueError, RefreshError) as exc:
        print(f"agent={args.agent} status=error reason={exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
