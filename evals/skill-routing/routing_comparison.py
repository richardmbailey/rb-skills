"""Check routing inputs before dispatch and bind results to the packets used."""

from __future__ import annotations

from collections import Counter
import hashlib
import json
import re
from pathlib import Path


CONDITIONS = ("baseline", "revised")


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def manifest_digest(manifest: dict) -> str:
    # Include the expanded family cases and all grading rules, outside the packets.
    return digest(json.dumps(manifest, sort_keys=True).encode())


def runs(manifest: dict):
    for condition in CONDITIONS:
        for trial in range(1, manifest["default_trials"] + 1):
            yield condition, trial, f"{condition}-trial-{trial}.jsonl"


def check_inputs(manifest: dict, catalogues: dict, model: str, effort: str) -> list[str]:
    for field, value in (("model", model), ("reasoning_effort", effort)):
        if not isinstance(value, str) or value.strip().lower() in {
            "", "auto", "default", "unknown", "unspecified", "unavailable",
        }:
            raise ValueError(f"record the effective {field} before comparing")
    if sorted(manifest["conditions"]) != list(CONDITIONS):
        raise ValueError("comparison requires baseline and revised exactly once")
    trials = manifest["default_trials"]
    if type(trials) is not int or not 1 <= trials <= 20:
        raise ValueError("invalid default_trials")
    cases = manifest["cases"]
    if not cases:
        raise ValueError("no routing cases")
    errors = []
    for case_id, count in Counter(c["id"] for c in cases).items():
        if count > 1:
            errors.append(f"duplicate case: {case_id}")
    names = {}
    for condition in CONDITIONS:
        names[condition] = {}
        for skill in catalogues[condition]:
            name = skill["name"]
            if name in names[condition]:
                errors.append(f"{condition}: duplicate skill {name}")
            names[condition][name] = skill["description"]
        if not names[condition]:
            errors.append(f"{condition}: empty catalogue")
        for case in cases:
            expected = case["expected"]
            if expected["outcome"] == "select" and expected["skill"] not in names[condition]:
                errors.append(f"{condition}: {case['id']} requires absent {expected['skill']}")
    before, after = names["baseline"], names["revised"]
    for label, difference in (("removed", before.keys() - after.keys()),
                              ("added", after.keys() - before.keys())):
        if difference:
            errors.append(f"{label} skills: {', '.join(sorted(difference))}")
    if errors:
        raise ValueError("incompatible comparison:\n" + "\n".join(errors))
    return sorted(name for name in before if before[name] != after[name])


def check_results(directory: Path, manifest: dict, rows: list[dict]) -> dict:
    info = json.loads((directory / "comparison.json").read_text(encoding="utf-8"))
    if info["manifest_sha256"] != manifest_digest(manifest):
        raise ValueError("manifest changed since packet generation")
    if info["case_ids"] != [case["id"] for case in manifest["cases"]]:
        raise ValueError("case order changed since packet generation")
    expected = {}
    if not re.fullmatch(r"[0-9a-f]{40}(?:[0-9a-f]{24})?", info.get("reference", "")):
        raise ValueError("missing or invalid resolved reference")
    catalogues = {}
    for condition, trial, filename in runs(manifest):
        data = (directory / filename).read_bytes()
        if digest(data) != info["files"][filename]:
            raise ValueError(f"packet file changed: {filename}")
        lines = data.splitlines()
        if len(lines) != len(manifest["cases"]):
            raise ValueError(f"wrong packet count in {filename}")
        for case, line in zip(manifest["cases"], lines):
            key = (case["id"], condition, trial)
            packet = json.loads(line)
            if packet["user_request"] != case["prompt"]:
                raise ValueError(f"unexpected packet for {key}")
            skills = packet["available_skills"]
            if skills != catalogues.setdefault(condition, skills):
                raise ValueError(f"catalogue changed within {condition} at {key}")
            expected[key] = digest(line)

    changes = check_inputs(manifest, catalogues, info["model"], info["reasoning_effort"])
    if changes != info["changed_descriptions"]:
        raise ValueError("description changes do not match the packets")
    choices = {s["name"] for s in catalogues["baseline"]}
    for row in rows:
        key = (row["case_id"], row["condition"], row["trial"])
        if type(row["trial"]) is not int or key not in expected:
            raise ValueError(f"duplicate or unexpected result: {key}")
        if row.get("packet_sha256") != expected.pop(key):
            raise ValueError(f"missing or mismatched packet digest for {key}")
        for field in ("model", "reasoning_effort"):
            if row.get(field) != info[field]:
                raise ValueError(f"missing or mismatched {field} for {key}")
        if row.get("outcome") == "select" and row.get("skill") not in choices:
            raise ValueError(f"selection outside the offered catalogue for {key}")
    if expected:
        raise ValueError(f"missing {len(expected)} results, including {next(iter(expected))}")
    return info
