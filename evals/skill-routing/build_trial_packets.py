#!/usr/bin/env python3
"""Build blinded JSONL packets for independent semantic routing trials."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

from routing_comparison import CONDITIONS, check_inputs, digest, manifest_digest, runs
from routing_manifest import load_manifest


def extract_description(text: str, source: str) -> tuple[str, str]:
    """Preserve historical single-run packets with the original scalar reader."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError(f"missing frontmatter in {source}")
    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise ValueError(f"unterminated frontmatter in {source}") from exc

    name = ""
    description = ""
    for line in lines[1:end]:
        if line[:1].isspace():
            continue
        if line.startswith("name:"):
            name = parse_scalar(line.split(":", 1)[1], source, "name")
        elif line.startswith("description:"):
            description = parse_scalar(
                line.split(":", 1)[1], source, "description"
            )
    if not name or not description:
        raise ValueError(f"name or description missing in {source}")
    return name, description


def parse_scalar(raw: str, source: str, field: str) -> str:
    value = raw.strip()
    if not value or value in {"|", ">", "|-", ">-", "|+", ">+"}:
        raise ValueError(f"{field} must be a one-line scalar in {source}")
    if value[0] in {'"', "'"}:
        if len(value) < 2 or value[-1] != value[0]:
            raise ValueError(f"unterminated quoted {field} in {source}")
        value = value[1:-1]
    return value


def read_at_condition(
    repo: Path,
    baseline_repo: Path,
    relative: Path,
    condition: str,
    baseline: str,
) -> str:
    if condition == "baseline":
        result = subprocess.run(
            [
                "git",
                "-C",
                str(baseline_repo),
                "show",
                f"{baseline}:{relative.as_posix()}",
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        return result.stdout
    return (repo / relative).read_text(encoding="utf-8")


def discover_skill_paths(
    repo: Path, baseline_repo: Path, condition: str, baseline: str
) -> list[Path]:
    if condition == "revised":
        return sorted(path.relative_to(repo) for path in repo.glob("*/SKILL.md"))

    result = subprocess.run(
        ["git", "-C", str(baseline_repo), "ls-tree", "-r", "--name-only", baseline],
        check=True,
        capture_output=True,
        text=True,
    )
    return sorted(
        Path(line)
        for line in result.stdout.splitlines()
        if len(Path(line).parts) == 2
        and Path(line).parts[0].startswith("rb-")
        and Path(line).name == "SKILL.md"
    )


def catalogue(
    repo: Path, baseline_repo: Path, condition: str, reference: str, *, matched: bool = False
) -> list[dict]:
    paths = discover_skill_paths(repo, baseline_repo, condition, reference)
    sources = {
        path.as_posix(): read_at_condition(repo, baseline_repo, path, condition, reference)
        for path in paths
        if not matched or path.parts[0].startswith("rb-")
    }
    if matched:
        result = subprocess.run(
            ["ruby", str(Path(__file__).with_name("skill_frontmatter.rb"))],
            input=json.dumps(sources), capture_output=True, text=True, encoding="utf-8",
            timeout=30,
        )
        if result.returncode:
            raise ValueError(f"{condition}: {result.stderr.strip()}")
        return json.loads(result.stdout)

    metadata = []
    for source, text in sources.items():
        name, description = extract_description(text, source)
        metadata.append({"name": name, "description": description})
    return metadata


def write_packets(path: Path, cases: list[dict], metadata: list[dict],
                  condition: str, trial: int, *, blinded: bool = False) -> None:
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for case in cases:
            packet = {
                "user_request": case["prompt"],
                "available_skills": metadata,
                "allowed_outcomes": ["select", "clarify", "no_skill"],
                "response_schema": {
                    "outcome": "select|clarify|no_skill",
                    "skill": "skill name when outcome=select, otherwise null",
                    "confidence": "high|medium|low",
                    "explanation": "one sentence"
                }
            }
            if not blinded:  # Keep the historical seven-field response schema.
                packet.update(case_id=case["id"], condition=condition, trial=trial)
                packet["response_schema"].update(
                    case_id="string", condition="baseline|revised", trial="integer",
                )
            handle.write(json.dumps(packet, sort_keys=True) + "\n")


def prepare_comparison(args, manifest: dict, baseline_repo: Path) -> None:
    if not re.fullmatch(r"[0-9a-fA-F]{7,64}", args.reference):
        raise ValueError("use a pre-edit Git commit ID for --reference")
    reference = subprocess.check_output(
        ["git", "-C", str(baseline_repo), "rev-parse", "--verify", args.reference + "^{commit}"],
        text=True,
    ).strip()
    catalogues = {
        side: catalogue(args.repo, baseline_repo, side, reference, matched=True)
        for side in CONDITIONS
    }
    changes = check_inputs(manifest, catalogues, args.model, args.effort)
    for skills in catalogues.values():
        skills.sort(key=lambda skill: skill["name"])
    info = {
        "case_ids": [case["id"] for case in manifest["cases"]],
        "reference": reference, "model": args.model, "reasoning_effort": args.effort,
        "manifest_sha256": manifest_digest(manifest), "changed_descriptions": changes,
        "files": {},
    }
    # Never mix packets with an earlier attempt. A completed set has its receipt.
    args.output.mkdir(parents=True, exist_ok=False)
    for side, trial, filename in runs(manifest):
        path = args.output / filename
        write_packets(path, manifest["cases"], catalogues[side], side, trial, blinded=True)
        info["files"][filename] = digest(path.read_bytes())
    (args.output / "comparison.json").write_text(
        json.dumps(info, indent=2, sort_keys=True) + "\n", encoding="utf-8",
    )
    print(f"WROTE: {args.output} ({len(changes)} description changes, {len(info['files'])} runs)")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--reference", help="pre-edit commit ID for a complete matched comparison")
    mode.add_argument("--condition", choices=("baseline", "revised"), help="single historical run")
    parser.add_argument("--model", help="production model for the matched comparison")
    parser.add_argument("--effort", help="effective production reasoning effort")
    parser.add_argument("--trial", type=int, help="trial number for a single run")
    parser.add_argument("--output", type=Path, required=True, help="new comparison directory or single JSONL file")
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--baseline-repo", type=Path, help="Git repository containing the reference")
    args = parser.parse_args()
    baseline_repo = args.baseline_repo or args.repo

    try:
        manifest = load_manifest(args.manifest)
        if args.reference is not None:
            if args.trial is not None:
                parser.error("--reference generates every trial")
            prepare_comparison(args, manifest, baseline_repo)
        else:
            if args.model is not None or args.effort is not None:
                parser.error("--model and --effort are for --reference comparisons")
            if args.trial is None or not 1 <= args.trial <= manifest["default_trials"]:
                parser.error("--trial must be within the manifest default_trials range")
            metadata = catalogue(args.repo, baseline_repo, args.condition, manifest["baseline_commit"])
            args.output.parent.mkdir(parents=True, exist_ok=True)
            write_packets(args.output, manifest["cases"], metadata, args.condition, args.trial)
            print(f"WROTE: {args.output} ({len(manifest['cases'])} packets)")
    except (KeyError, TypeError, ValueError, OSError, subprocess.SubprocessError) as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
