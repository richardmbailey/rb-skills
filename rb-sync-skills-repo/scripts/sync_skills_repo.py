#!/usr/bin/env python3
"""Install or sync agent skill folders from a local repository."""

from __future__ import annotations

import argparse
import fnmatch
import os
import shutil
import subprocess
import sys
import tempfile
import uuid
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path


EXCLUDED_DIRS = {
    ".git",
    ".hg",
    ".svn",
    ".system",
    ".rb-agent-global-backups",
    "__pycache__",
    "codex-primary-runtime",
    "node_modules",
    "output",
    "outputs",
}

COPY_IGNORE_PATTERNS = (
    ".git",
    ".hg",
    ".svn",
    ".DS_Store",
    ".pytest_cache",
    ".ruff_cache",
    ".venv",
    "*.egg-info",
    "__pycache__",
    "*.pyc",
    ".env",
    ".env.*",
)


@dataclass(frozen=True)
class SkillCandidate:
    name: str
    path: Path
    frontmatter_name: str | None


@dataclass(frozen=True)
class Destination:
    path: Path
    agent: str
    reason: str


def codex_dest() -> Path:
    return Path.home() / ".agents" / "skills"


def claude_dest() -> Path:
    return Path.home() / ".claude" / "skills"


def looks_like_claude_code() -> bool:
    if os.environ.get("CLAUDE_PROJECT_DIR") or os.environ.get("CLAUDE_SESSION_ID"):
        return True
    if (Path.home() / ".claude").exists():
        return True
    return shutil.which("claude") is not None


def default_dest(agent: str) -> Destination:
    if agent == "codex":
        return Destination(codex_dest(), "codex", "forced with --agent codex")
    if agent == "claude":
        return Destination(claude_dest(), "claude", "forced with --agent claude")

    if os.environ.get("CODEX_HOME"):
        return Destination(codex_dest(), "codex", "CODEX_HOME indicates Codex is configured")

    codex_path = Path.home() / ".codex"
    if codex_path.exists():
        return Destination(codex_dest(), "codex", "~/.codex indicates Codex is configured")

    if looks_like_claude_code():
        return Destination(claude_dest(), "claude", "Claude Code was detected")

    return Destination(codex_dest(), "codex", "default fallback")


def parse_frontmatter_name(skill_md: Path) -> str | None:
    try:
        text = skill_md.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        text = skill_md.read_text(encoding="utf-8-sig")

    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None

    for line in lines[1:]:
        stripped = line.strip()
        if stripped == "---":
            return None
        if stripped.startswith("name:"):
            value = stripped.split(":", 1)[1].strip()
            return value.strip("\"'")
    return None


def discover_skills(source: Path, allow_name_mismatch: bool) -> list[SkillCandidate]:
    source = source.resolve()
    if not source.exists():
        raise SystemExit(f"Source does not exist: {source}")
    if not source.is_dir():
        raise SystemExit(f"Source is not a directory: {source}")

    candidates: list[SkillCandidate] = []
    if (source / "SKILL.md").is_file():
        candidates.append(candidate_from_dir(source, allow_name_mismatch))
    else:
        for child in sorted(source.iterdir(), key=lambda p: p.name):
            if not child.is_dir():
                continue
            if child.name.startswith(".") or child.name in EXCLUDED_DIRS:
                continue
            if (child / "SKILL.md").is_file():
                candidates.append(candidate_from_dir(child, allow_name_mismatch))

    if not candidates:
        raise SystemExit(f"No skill folders with SKILL.md found in {source}")
    return candidates


def candidate_from_dir(path: Path, allow_name_mismatch: bool) -> SkillCandidate:
    name = path.name
    frontmatter_name = parse_frontmatter_name(path / "SKILL.md")
    if frontmatter_name is None:
        raise SystemExit(f"{path}/SKILL.md is missing frontmatter name")
    if frontmatter_name != name and not allow_name_mismatch:
        raise SystemExit(
            f"{path}/SKILL.md name is {frontmatter_name!r}, but folder is {name!r}. "
            "Fix the skill or pass --allow-name-mismatch."
        )
    return SkillCandidate(name=name, path=path.resolve(), frontmatter_name=frontmatter_name)


def filter_candidates(candidates: list[SkillCandidate], names: list[str] | None) -> list[SkillCandidate]:
    if not names:
        return candidates
    by_name = {candidate.name: candidate for candidate in candidates}
    missing = [name for name in names if name not in by_name]
    if missing:
        available = ", ".join(sorted(by_name))
        raise SystemExit(f"Requested skills not found: {', '.join(missing)}. Available: {available}")
    return [by_name[name] for name in names]


def should_ignore(_dir: str, names: list[str]) -> set[str]:
    ignored: set[str] = set()
    for name in names:
        if any(fnmatch.fnmatch(name, pattern) for pattern in COPY_IGNORE_PATTERNS):
            ignored.add(name)
    return ignored


def backup_path_for(target: Path, backup_root: Path) -> Path:
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    return backup_root / f"{target.name}-{timestamp}-{uuid.uuid4().hex}"


def copy_contents(root: Path, *, shared: bool = False, generic: bool = False) -> dict[str, tuple[bytes, int]]:
    """Compare actual standalone files. Only validated top-level resource links are shared."""
    files = {}

    def raise_error(error):
        raise error

    for folder, dirs, names in os.walk(root, followlinks=shared or generic, onerror=raise_error):
        parent = Path(folder)
        ignored = should_ignore(folder, dirs + names)
        dirs[:] = [d for d in dirs if d not in ignored]
        for entry in dirs + names:
            if entry in ignored:
                continue
            path = parent / entry
            if path.is_symlink() and not generic and not (shared and parent == root):
                raise ValueError(f"Unexpected link in skill copy: {path}")
            if entry in names:
                if not path.is_file():
                    raise ValueError(f"Not a regular skill file: {path}")
                files[str(path.relative_to(root))] = (path.read_bytes(), path.stat().st_mode & 0o111)
    return files


def current(candidate: SkillCandidate, target: Path, mode: str, lean: bool, managed: bool) -> bool:
    if mode == "symlink":
        try:
            return (target.is_symlink() and target.resolve(strict=True) == candidate.path
                    and bool((target / "SKILL.md").read_bytes()))
        except (OSError, RuntimeError):
            return False
    if target.is_symlink() or not target.is_dir():
        return False
    try:
        installed = copy_contents(target)
    except (OSError, ValueError):
        return False
    return installed == copy_contents(candidate.path, shared=lean, generic=not managed)


def identity(path: Path):
    try:
        state = path.lstat()
    except FileNotFoundError:
        return None
    return state.st_dev, state.st_ino, state.st_ctime_ns


def codex_discovery_roots() -> set[Path]:
    other = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex") / "skills"
    return {codex_dest().resolve(), other.expanduser().resolve()}


@contextmanager
def activation_lock(dest: Path, managed: bool):
    # A single Codex session searches both global directories.
    scope = Path.home() if managed and dest.resolve() in codex_discovery_roots() else dest
    scope.mkdir(parents=True, exist_ok=True)
    lock = scope / ".rb-profile-switch.lock"
    try:
        lock.mkdir()
    except FileExistsError:
        raise ValueError(f"Another installation may be active. Inspect {lock} before retrying.") from None
    try:
        dest.mkdir(parents=True, exist_ok=True)
        yield
    finally:
        lock.rmdir()


def sync_candidates(candidates, dest, args, *, managed, repo=None):
    """Plan the selection first. Restore every replaced entry if activation fails."""
    lean = args.profile == "lean"
    backup_root = dest / ".skill-backups"
    if backup_root.is_symlink() or (backup_root.exists() and not backup_root.is_dir()):
        raise ValueError(f"Unsafe backup directory: {backup_root}")
    changes = []
    conflicts = []
    observed = {}
    for candidate in candidates:
        target = dest / candidate.name
        observed[target] = identity(target)
        if current(candidate, target, args.mode, lean, managed):
            print(f"ok: {target} matches {candidate.path}")
            continue
        if args.check:
            conflicts.append(f"Missing or incorrect {args.mode}: {target} (expected {candidate.path})")
            continue
        exists = observed[target] is not None
        if exists and not args.replace:
            conflicts.append(f"skip: {target} already exists (use --replace to back it up)")
            continue
        backup = backup_path_for(target, backup_root) if exists else None
        changes.append((candidate, target, backup))

    for message in conflicts:
        print(message)
    if args.dry_run:
        for candidate, target, backup in changes:
            action = f"backup {target} -> {backup}; " if backup else ""
            print(f"dry-run: {action}{args.mode} {candidate.path} -> {target}")
        if conflicts and managed:
            print("Resolve conflicts before installing this profile. No changes made.")
        return 0
    if conflicts and (args.check or managed):
        return 1
    if not changes:
        return 0

    completed = []
    with activation_lock(dest, managed), tempfile.TemporaryDirectory(prefix=".rb-stage-", dir=dest) as tmp:
        if managed and repo is not None:
            guard_codex_profiles(repo, dest, candidates, args.profile)
        stage = Path(tmp)
        for candidate, target, _ in changes:
            pending = stage / candidate.name
            if args.mode == "symlink":
                pending.symlink_to(candidate.path, target_is_directory=True)
            else:
                if managed:
                    copy_contents(candidate.path, shared=lean)
                shutil.copytree(candidate.path, pending, ignore=should_ignore)
        try:
            for candidate, target, backup in changes:
                if identity(target) != observed[target]:
                    raise ValueError(f"Destination changed during installation: {target}")
                if backup is not None:
                    backup_root.mkdir(exist_ok=True)
                    if backup_root.is_symlink() or os.path.lexists(backup):
                        raise ValueError(f"Backup location changed during installation: {backup}")
                    target.rename(backup)
                completed.append((target, backup))
                (stage / candidate.name).rename(target)
            for candidate, target, _ in changes:
                if not current(candidate, target, args.mode, lean, managed):
                    raise ValueError(f"Failed installation check: {target}")
        except BaseException:
            for target, backup in reversed(completed):
                if os.path.lexists(target):
                    target.rename(stage / target.name)
                if backup is not None:
                    backup.rename(target)
            raise
    for candidate, target, backup in changes:
        print(f"{args.mode} {candidate.path} -> {target}" + (f"; backup: {backup}" if backup else ""))
    return 0


def guard_codex_profiles(repo: Path, dest: Path, candidates, profile: str | None) -> None:
    """A second global discovery tree or partial switch must not mix the two profiles."""
    roots = codex_discovery_roots()
    chosen = dest.resolve()
    selected = {c.name for c in candidates}
    lean = repo / "profiles/lean"
    for root in ({chosen} if chosen not in roots else roots):
        for definition in repo.glob("rb-*/SKILL.md"):
            name = definition.parent.name
            path = root / name
            if not os.path.lexists(path):
                continue
            guided = definition.parent
            variant = lean / name
            if root == chosen and name in selected:
                if (profile is None and (path / "SKILL.md").is_file()
                        and (path / "SKILL.md").read_bytes() != definition.read_bytes()):
                    raise ValueError(f"Cannot confirm the installed profile at {path}. "
                                     "Specify --profile guided or --profile lean.")
                continue
            expected = variant.resolve(strict=True) if profile == "lean" else guided
            if path.is_symlink() and path.resolve() == expected:
                continue
            if (root == chosen and not path.is_symlink() and (path / "SKILL.md").is_file()
                    and not (path / "SKILL.md").is_symlink()
                    and (path / "SKILL.md").read_bytes() == (expected / "SKILL.md").read_bytes()):
                continue
            raise ValueError(f"Conflicting profile at {path}. Use one discovery directory "
                             "and switch all installed RB skills together.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Install or sync Codex or Claude Code skill folders from a local repository.",
    )
    parser.add_argument("source", nargs="?", help="Repo root, skills subdirectory, or a single skill folder.")
    parser.add_argument(
        "--agent",
        choices=("auto", "codex", "claude"),
        default="auto",
        help="Destination agent for default install path. Auto tries Codex first, then Claude Code.",
    )
    parser.add_argument("--dest", type=Path, help="Destination skills directory. Overrides --agent.")
    parser.add_argument("--mode", choices=("symlink", "copy"), default="symlink", help="Install mode.")
    parser.add_argument("--profile", choices=("guided", "lean"), help="Instruction profile (default: guided).")
    parser.add_argument("--check", action="store_true", help="Verify the selected links or copies without writing.")
    parser.add_argument("--skills", nargs="+", help="Specific skill folder names to install.")
    parser.add_argument("--dry-run", action="store_true", help="Print planned actions without writing.")
    parser.add_argument("--replace", action="store_true", help="Back up and replace existing destination skills.")
    parser.add_argument("--allow-name-mismatch", action="store_true", help="Allow SKILL.md name to differ from folder.")
    parser.add_argument("--list", action="store_true", help="List discovered skills without installing.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not args.source:
        parser.error("source is required")
    if args.check and (args.list or args.dry_run or args.replace):
        parser.error("--check cannot be combined with --list, --dry-run or --replace")
    if args.skills and len(args.skills) != len(set(args.skills)):
        parser.error("Specify each selected skill once")
    source = Path(args.source).expanduser().absolute()
    if args.dest:
        destination = Destination(args.dest.expanduser(), "custom", "set with --dest")
    else:
        destination = default_dest(args.agent)
    dest = destination.path
    effective_agent = args.agent if args.agent != "auto" else (default_dest("auto").agent if args.dest else destination.agent)
    single = (source / "SKILL.md").is_file()
    pack = source.parent if single else source
    if pack.name == "lean" and pack.parent.name == "profiles":
        raise ValueError("Select the repository root with --profile lean, not the profile subdirectory")
    managed = (pack / "profiles/lean").is_dir()
    selection = args.profile or "guided"
    if selection == "lean":
        if not managed:
            raise ValueError(f"No Lean profile in {pack}. Use the RB repository root.")
        from skill_profiles import lean_root
        root = lean_root(pack.resolve())
    else:
        root = pack
    if not args.list and (dest.resolve().is_relative_to(pack.resolve()) or
                          pack.resolve().is_relative_to(dest.resolve())) and (managed or not single):
        raise ValueError(f"Source and destination must not overlap: {pack}, {dest}")

    claude_source = source
    if single and ((pack / "platforms/claude").is_dir() or (pack / "rb-sync-skills-repo/scripts/sync_skills_repo.py").is_file()):
        claude_source = pack
    if single and args.skills and args.skills != [source.name]:
        raise ValueError("A single-skill source only supports its own name in --skills")
    claude_names = args.skills or ([source.name] if claude_source != source else None)
    claude_installer = claude_source / "platforms" / "claude" / "install.py"
    rb_repository = (claude_source / "rb-sync-skills-repo/scripts/sync_skills_repo.py").is_file() or (claude_source / "platforms/claude/profile.json").is_file()
    if effective_agent == "claude" and (managed or rb_repository) and not claude_installer.is_file():
        raise ValueError("RB Claude adapter is missing; restore platforms/claude/install.py before installing")
    if effective_agent == "claude" and claude_installer.is_file():
        print(f"RB Claude profile: generating real copies of {selection} instructions; requested symlink/copy mode is superseded.", flush=True)
        if args.list:
            import importlib.util
            sys.dont_write_bytecode = True
            spec = importlib.util.spec_from_file_location("rb_claude_install", claude_installer)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            _, supported = module.load_profile(claude_source.resolve())
            selected = set(claude_names or supported)
            if not selected <= supported:
                raise ValueError("Unsupported Claude skills: " + ", ".join(sorted(selected - supported)))
            for name in sorted(selected):
                print(name)
            return 0
        command = [sys.executable, "-B", str(claude_installer), str(claude_source), "--dest", str(dest)]
        if claude_names:
            command += ["--skills", *claude_names]
        if args.profile:
            command += ["--profile", args.profile]
        if args.dry_run:
            command.append("--dry-run")
        if args.replace:
            command.append("--replace")
        if args.check:
            command.append("--check")
        return subprocess.run(command, check=False).returncode
    candidates = discover_skills(root / source.name if single else root, args.allow_name_mismatch)
    candidates = filter_candidates(candidates, args.skills)
    if args.list:
        for candidate in candidates:
            print(f"{candidate.name}\t{candidate.path}")
        return 0

    if managed:
        guard_codex_profiles(pack.resolve(), dest, candidates, args.profile)
        print(f"Instruction profile: {selection}")
    print(f"Source: {source.resolve()}")
    print(f"Destination: {dest.resolve()} ({destination.agent}; {destination.reason})")
    print(f"Mode: {args.mode}")
    print(f"Skills: {', '.join(candidate.name for candidate in candidates)}")
    result = sync_candidates(candidates, dest, args, managed=managed, repo=pack.resolve())
    if result == 0 and not args.dry_run and not args.check:
        if destination.agent == "codex":
            print("Done. Codex detects skill changes automatically; restart only if the skills do not appear.")
        else:
            print("Done. Restart or reload the target agent if newly installed skills are not visible.")
    return result


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, ValueError) as error:
        raise SystemExit(f"Sync failed: {error}") from None
