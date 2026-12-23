"""Validate the repository's Lean view before selecting any instruction files."""
from __future__ import annotations

import os
from pathlib import Path


# Changing these gates requires one review of the canonical instructions.
SHARED = frozenset({
    "rb-assess-plan-safety",
    "rb-create-low-level-plan",
    "rb-create-safe-operation-policy",
    "rb-safe-operation",
})


def _header(path: Path) -> bytes:
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"Expected a regular skill file: {path}")
    data = path.read_bytes()
    header, end, body = data.partition(b"\n---\n")
    if not header.startswith(b"---\n") or not end or not body.strip():
        raise ValueError(f"Missing frontmatter or body: {path}")
    body.decode("utf-8")
    return header


def _shared_link(path: Path, original: Path) -> None:
    if (not path.is_symlink() or os.readlink(path) != os.path.relpath(original, path.parent)
            or not original.exists() or original.is_symlink()):
        raise ValueError(f"Expected a relative link from {path} to {original}. "
                         "Use a checkout with Git symlinks enabled.")


def lean_root(repo: Path) -> Path:
    """Never fall back to another skill, archive, or incomplete profile."""
    base = repo / "profiles" / "lean"
    if base.parent.is_symlink() or base.is_symlink() or not base.is_dir():
        raise ValueError(f"Missing or unsafe Lean profile: {base}")
    active = {p.name for p in repo.glob("rb-*") if (p / "SKILL.md").is_file()}
    present = {p.name for p in base.iterdir() if not p.name.startswith(".")}
    if not active or present != active:
        raise ValueError(f"Lean profile must match the active pack. Differences: {sorted(active ^ present)}")
    for name in sorted(active):
        original = repo / name
        view = base / name
        if original.is_symlink():
            raise ValueError(f"Invalid source directory: {original}")
        if name in SHARED:
            _shared_link(view, original)
            _header(original / "SKILL.md")
            continue
        if view.is_symlink() or not view.is_dir():
            raise ValueError(f"Expected a Lean instruction directory: {view}")
        if _header(original / "SKILL.md") != _header(view / "SKILL.md"):
            raise ValueError(f"Guided and Lean frontmatter differ for {name}")
        resources = {p.name for p in original.iterdir()
                     if not p.name.startswith(".") and p.name not in {"SKILL.md", "__pycache__"}}
        entries = {p.name for p in view.iterdir() if not p.name.startswith(".") and p.name != "SKILL.md"}
        if resources != entries:
            raise ValueError(f"Lean resources differ for {name}: {sorted(resources ^ entries)}")
        for item in sorted(resources):
            _shared_link(view / item, original / item)
    return base
