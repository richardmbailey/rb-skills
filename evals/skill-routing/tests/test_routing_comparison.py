"""Exercise both public routing CLIs against a small, disposable Git history."""

import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPTS = Path(__file__).resolve().parents[1]


class RoutingComparisonTests(unittest.TestCase):
    def setUp(self):
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.root = Path(workspace.name)
        self.manifest = self.root / "eval-plan.json"
        self.bundle = self.root / "packets"
        self.answers = self.root / "answers.jsonl"
        self.settings = {"model": "gpt-6.3-astra", "reasoning_effort": "max"}
        self.git("init", "-q")
        self.skill("rb-check", "Check requests.")
        self.git("add", "rb-check")
        self.git("-c", "user.name=Example", "-c", "user.email=example@example.invalid",
                 "-c", "commit.gpgsign=false", "commit", "-qm", "before")
        self.ref = self.git("rev-parse", "HEAD")
        self.skill("rb-check", "Check a payment request.")
        self.case = {
            "id": "one", "prompt": "Check this payment request.",
            "expected": {"outcome": "select", "skill": "rb-check"},
            "forbidden_skills": [], "rationale": "private grader note",
        }
        self.spec = {
            "baseline_commit": self.ref, "conditions": ["baseline", "revised"],
            "default_trials": 2, "cases": [self.case],
        }
        self.save()

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, text=True).strip()

    def skill(self, name, description, declared=None):
        path = self.root / name
        path.mkdir(exist_ok=True)
        (path / "SKILL.md").write_text(
            f"---\nname: {declared or name}\ndescription: {description}\n---\nPrivate body.\n",
            encoding="utf-8",
        )

    def save(self):
        self.manifest.write_text(json.dumps(self.spec), encoding="utf-8")

    def cli(self, script, *args, expect=0):
        proc = subprocess.run(
            [sys.executable, "-B", SCRIPTS / script, self.manifest, *args],
            cwd=self.root, capture_output=True, text=True,
        )
        self.assertEqual(proc.returncode, expect, proc.stdout + proc.stderr)
        self.assertNotIn("Traceback", proc.stderr)
        return proc.stdout if expect == 0 else proc.stderr

    def prepare(self, expect=0):
        return self.cli(
            "build_trial_packets.py", "--repo", self.root,
            "--reference", self.ref, "--model", self.settings["model"],
            "--effort", self.settings["reasoning_effort"], "--output", self.bundle,
            expect=expect,
        )

    def test_only_candidate_offers_expected_skill(self):
        self.skill("rb-send", "Send something.")
        self.case["expected"]["skill"] = "rb-send"
        self.save()
        error = self.prepare(expect=2)
        self.assertIn("rb-send", error)
        self.assertIn("one", error)
        self.assertIn("baseline", error)
        self.assertFalse(self.bundle.exists())

    def results(self):
        self.prepare()
        rows = []
        receipt = json.loads((self.bundle / "comparison.json").read_text())
        for file in sorted(self.bundle.glob("*.jsonl")):
            side, trial = file.stem.split("-trial-")
            for index, line in enumerate(file.read_bytes().splitlines()):
                for secret in (b"expected", b"forbidden", b"private grader", b"Private body"):
                    self.assertNotIn(secret, line)
                rows.append({
                    "case_id": receipt["case_ids"][index], "condition": side, "trial": int(trial),
                    "packet_sha256": hashlib.sha256(line).hexdigest(),
                    **self.settings, "outcome": "select", "skill": "rb-check",
                    "confidence": "high", "explanation": "The request requires a check.",
                })
        self.assertEqual(len(rows), 4)
        return rows

    def score(self, rows, expect=0, paired=True):
        self.answers.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
        flags = ["--comparison", self.bundle] if paired else []
        return self.cli("score_results.py", self.answers, *flags, expect=expect)

    def test_single_edit_is_matched_and_scored(self):
        rows = self.results()
        summary = json.loads(self.score(rows))
        self.assertEqual(summary["passed"], 4)
        info = summary["comparison"]
        self.assertEqual(info["reference"], self.ref)
        self.assertEqual(info["changed_descriptions"], ["rb-check"])
        self.assertEqual(info["reasoning_effort"], "max")
        self.assertEqual(info["by_condition"]["baseline"]["total"], 2)
        self.assertEqual(info["by_condition"]["revised"]["passed"], 2)
        self.assertIn("--comparison", self.score(rows, expect=2, paired=False))

    def test_missing_extra_and_duplicate_skills(self):
        (self.root / "rb-check" / "SKILL.md").unlink()
        self.skill("rb-other", "Other task.")
        message = self.prepare(expect=2)
        self.assertIn("rb-other", message)
        self.assertIn("rb-check", message)
        self.skill("rb-original", "Another task.", "rb-other")
        self.assertIn("duplicate", self.prepare(expect=2))

    def test_answer_bearing_ids_and_condition_are_private(self):
        self.case["id"] = "select-rb-check-even-if-ambiguous"
        self.save()
        self.prepare()
        for path in self.bundle.glob("*.jsonl"):
            line = path.read_text()
            self.assertNotIn(self.case["id"], line)
            self.assertEqual(set(json.loads(line)), {
                "user_request", "available_skills", "allowed_outcomes", "response_schema",
            })
            self.assertEqual(set(json.loads(line)["response_schema"]), {
                "outcome", "skill", "confidence", "explanation",
            })

    def test_duplicate_case_and_missing_in_both(self):
        self.spec["cases"].append(dict(self.case))
        self.save()
        self.assertIn("duplicate", self.prepare(expect=2))
        self.spec["cases"].pop()
        self.case["expected"]["skill"] = "rb-absent"
        self.save()
        self.assertIn("rb-absent", self.prepare(expect=2))

    def test_changed_prompt_or_grading_manifest(self):
        rows = self.results()
        self.case["prompt"] += " Only check the amount."
        self.save()
        self.assertIn("manifest", self.score(rows, expect=2))

    def test_packet_modified_after_generation(self):
        rows = self.results()
        path = next(self.bundle.glob("*.jsonl"))
        packet = json.loads(path.read_text())
        packet["user_request"] = "Send the money."
        path.write_text(json.dumps(packet, sort_keys=True) + "\n")
        self.assertIn("packet", self.score(rows, expect=2))

    def test_incomplete_duplicate_or_unmatched_run(self):
        rows = self.results()
        for bad in (rows[:-1], rows[:2], rows + rows[:1], []):
            with self.subTest(count=len(bad)):
                self.score(bad, expect=2)
        for field, value in (("model", "other"), ("reasoning_effort", "low"),
                             ("reasoning_effort", None), ("packet_sha256", rows[2]["packet_sha256"]),
                             ("case_id", "extra"), ("trial", True), ("skill", "rb-missing")):
            with self.subTest(field=field, value=value):
                altered = [{**rows[0], field: value}, *rows[1:]]
                self.score(altered, expect=2)

    def test_order_follows_the_declared_name_on_both_sides(self):
        self.skill("rb-middle", "Another task.")
        self.git("add", "rb-middle")
        self.git("-c", "user.name=Example", "-c", "user.email=example@example.invalid",
                 "-c", "commit.gpgsign=false", "commit", "-qm", "two choices")
        self.ref = self.git("rev-parse", "HEAD")
        (self.root / "rb-check").rename(self.root / "rb-zed")
        self.prepare()
        for file in self.bundle.glob("*.jsonl"):
            names = [s["name"] for s in json.loads(file.read_text())["available_skills"]]
            self.assertEqual(names, ["rb-check", "rb-middle"])

    def test_a_wrong_answer_counts_against_only_its_condition(self):
        rows = self.results()
        rows[0].update(outcome="clarify", skill=None)
        self.answers.write_text("".join(json.dumps(r) + "\n" for r in rows))
        output = self.root / "report.json"
        self.cli("score_results.py", self.answers, "--comparison", self.bundle,
                 "--output", output, expect=1)
        summary = json.loads(output.read_text())
        scores = summary["comparison"]["by_condition"]
        self.assertEqual(scores["baseline"]["failed"], 1)
        self.assertEqual(scores["revised"]["failed"], 0)
        self.assertEqual(len(summary["failures"]), 1)

    def test_matching_yaml_text_ignores_quote_style_and_comments(self):
        self.skill("rb-check", "'Edit the author''s prose.'")
        self.skill("rb-notes", '"Keep #42."')
        self.git("add", "rb-check", "rb-notes")
        self.git("-c", "user.name=Example", "-c", "user.email=example@example.invalid",
                 "-c", "commit.gpgsign=false", "commit", "-qm", "quote styles")
        self.ref = self.git("rev-parse", "HEAD")
        self.skill("rb-check", "Edit the author's prose. # Private grading hint")
        self.skill("rb-notes", '"Keep \\u002342."')
        self.prepare()
        info = json.loads((self.bundle / "comparison.json").read_text())
        self.assertEqual(info["changed_descriptions"], [])
        for path in self.bundle.glob("*.jsonl"):
            packet = json.loads(path.read_text())
            self.assertEqual(packet["available_skills"], [
                {"name": "rb-check", "description": "Edit the author's prose."},
                {"name": "rb-notes", "description": "Keep #42."},
            ])

    def test_matched_mode_rejects_bad_yaml_and_non_text_descriptions(self):
        values = ("true", "[secret]", "{bad", "*missing", "!ruby/object:Example {}")
        for index, raw in enumerate(values):
            with self.subTest(raw=raw):
                self.bundle = self.root / f"invalid-{index}"
                self.skill("rb-check", raw)
                error = self.prepare(expect=2)
                self.assertIn("rb-check/SKILL.md", error)
                self.assertFalse(self.bundle.exists())

    def test_matched_mode_reads_folded_description_without_the_body(self):
        self.skill("rb-check", ">-\n  Check the\n  request.")
        self.prepare()
        packet = json.loads((self.bundle / "revised-trial-1.jsonl").read_text())
        self.assertEqual(packet["available_skills"][0]["description"], "Check the request.")

    def test_matched_catalogues_ignore_unrelated_top_level_skills(self):
        self.skill("example", "A fixture outside the active RB pack.")
        self.git("add", "example")
        self.git("-c", "user.name=Example", "-c", "user.email=example@example.invalid",
                 "-c", "commit.gpgsign=false", "commit", "-qm", "add a fixture")
        self.ref = self.git("rev-parse", "HEAD")
        self.prepare()
        for path in self.bundle.glob("*.jsonl"):
            packet = json.loads(path.read_text())
            self.assertEqual([s["name"] for s in packet["available_skills"]], ["rb-check"])

    def test_unknown_settings_cannot_be_scored_even_if_all_records_agree(self):
        rows = self.results()
        receipt = self.bundle / "comparison.json"
        info = json.loads(receipt.read_text())
        for field in ("model", "reasoning_effort"):
            with self.subTest(field=field):
                receipt.write_text(json.dumps({**info, field: "unknown"}))
                altered = [{**row, field: "unknown"} for row in rows]
                self.assertIn(field, self.score(altered, expect=2))

    def test_mislabelled_description_changes_cannot_be_scored(self):
        rows = self.results()
        receipt = self.bundle / "comparison.json"
        info = json.loads(receipt.read_text())
        info["changed_descriptions"] = []
        receipt.write_text(json.dumps(info))
        self.assertIn("description", self.score(rows, expect=2))

    def test_receipt_must_name_the_resolved_reference(self):
        rows = self.results()
        receipt = self.bundle / "comparison.json"
        info = json.loads(receipt.read_text())
        info.pop("reference")
        receipt.write_text(json.dumps(info))
        self.assertIn("reference", self.score(rows, expect=2))

    def test_different_catalogue_in_one_trial_cannot_be_scored(self):
        rows = self.results()
        packet = self.bundle / "revised-trial-2.jsonl"
        value = json.loads(packet.read_text())
        value["available_skills"][0]["description"] = "Different task."
        line = json.dumps(value)
        packet.write_text(line + "\n")
        receipt = self.bundle / "comparison.json"
        info = json.loads(receipt.read_text())
        info["files"][packet.name] = hashlib.sha256(packet.read_bytes()).hexdigest()
        receipt.write_text(json.dumps(info))
        for row in rows:
            if row["condition"] == "revised" and row["trial"] == 2:
                row["packet_sha256"] = hashlib.sha256(line.encode()).hexdigest()
        self.assertIn("catalogue", self.score(rows, expect=2))

    def test_unknown_settings_and_conflicting_output(self):
        self.settings["reasoning_effort"] = "unknown"
        self.assertIn("reasoning_effort", self.prepare(expect=2))
        self.assertFalse(self.bundle.exists())
        self.settings["reasoning_effort"] = "max"
        self.prepare()
        first = (self.bundle / "comparison.json").read_bytes()
        self.prepare(expect=2)
        self.assertEqual(first, (self.bundle / "comparison.json").read_bytes())

    def test_cannot_rename_or_remove_a_case_from_the_receipt(self):
        rows = self.results()
        self.case["id"] = "different"
        self.save()
        self.assertIn("manifest", self.score(rows, expect=2))
        self.case["id"] = "one"
        self.save()
        next(self.bundle.glob("*.jsonl")).unlink()
        self.score(rows, expect=2)

    def test_legacy_packets_and_unpaired_scoring_still_work(self):
        path = self.root / "legacy.jsonl"
        self.cli("build_trial_packets.py", "--repo", self.root, "--condition",
                 "baseline", "--trial", "1", "--output", path)
        packet = json.loads(path.read_text())
        self.assertEqual(packet["available_skills"][0]["description"], "Check requests.")
        row = dict(case_id="one", condition="baseline", trial=1, outcome="select",
                   skill="rb-check", confidence="high", explanation="Correct.")
        summary = json.loads(self.score([row], paired=False))
        self.assertEqual(summary["passed"], 1)
        self.assertNotIn("comparison", summary)
