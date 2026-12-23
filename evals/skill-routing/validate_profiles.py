#!/usr/bin/env python3
"""Run the same skill contracts against the Lean instructions and shared resources."""
from __future__ import annotations

import sys
import tempfile
from pathlib import Path

import validate_consistency_contracts
import validate_instruction_contracts

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "rb-sync-skills-repo/scripts"))
from skill_profiles import SHARED, lean_root  # noqa: E402


def validate(repo: Path) -> list[str]:
    base = lean_root(repo)
    plans = repo / "evals/skill-routing"
    errors = validate_instruction_contracts.validate(plans / "instruction-contracts.json", base)
    # The cross-file checker also reads repository documentation and routing cases.
    # Expose those originals alongside the selected skills without copying either.
    with tempfile.TemporaryDirectory() as tmp:
        view = Path(tmp)
        for entry in repo.iterdir():
            if entry.name.startswith(".") and entry.name != ".github":
                continue
            target = base / entry.name if entry.name.startswith("rb-") else entry
            (view / entry.name).symlink_to(target, target_is_directory=target.is_dir())
        errors.extend(validate_consistency_contracts.validate(plans / "consistency-contracts.json", view))
    guided_total = lean_total = 0
    skills = sorted(repo.glob("rb-*/SKILL.md"))
    for src in skills:
        other = base / src.parent.name / src.name
        original = src.read_text(encoding="utf-8")
        variant = other.read_text(encoding="utf-8")
        if src.parent.name in SHARED and not src.samefile(other):
            errors.append(f"{src.parent.name} must share one canonical definition")
        guided_total += len(original.split())
        lean_total += len(variant.split())
    if lean_total >= guided_total:
        errors.append("The Lean profile must be shorter than Guided")
    if not errors:
        print(f"PASS: {len(skills)} skills. Guided {guided_total:,} words, "
              f"Lean {lean_total:,} words ({1 - lean_total / guided_total:.1%} shorter).")
    return errors


if __name__ == "__main__":
    try:
        failures = validate(ROOT)
    except (ValueError, OSError, RuntimeError) as exc:
        failures = [str(exc)]
    for failure in failures:
        print(f"FAIL: {failure}", file=sys.stderr)
    raise SystemExit(bool(failures))
