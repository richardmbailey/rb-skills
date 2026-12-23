"""Check both profiles using the public installers with an isolated HOME."""
from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

from test_skill_repairs import REPO, load_module

SYNC = REPO / "rb-sync-skills-repo/scripts/sync_skills_repo.py"
SETUP = REPO / "rb-install-skills/scripts/install_skills.py"
CLAUDE = REPO / "platforms/claude/install.py"
LEAN = REPO / "profiles/lean"


def snapshot(root):
    return {
        p.relative_to(root).as_posix(): (
            p.lstat().st_mtime_ns,
            os.readlink(p) if p.is_symlink() else p.read_bytes() if p.is_file() else None,
        )
        for p in root.rglob("*")
    }


class ProfileInstallTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.home = self.root / "home"
        self.home.mkdir()
        self.project = self.root / "project"
        self.project.mkdir()
        self.dest = self.root / "skills"
        self.modern = self.home / ".agents/skills"
        self.legacy = self.home / ".codex/skills"
        self.env = {"HOME": str(self.home), "PATH": os.defpath}
        self.names = sorted(p.parent.name for p in REPO.glob("rb-*/SKILL.md"))
        self.sample = "rb-diagnose"

    def cli(self, script, *args, ok=True, readonly=False):
        if readonly:
            before = snapshot(self.root)
        result = subprocess.run(
            [sys.executable, "-B", str(script), *map(str, args)], env=self.env,
            cwd=self.root, capture_output=True, text=True, timeout=45,
        )
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode == 0, ok, output)
        self.assertNotIn("Traceback", output)
        if readonly:
            self.assertEqual(snapshot(self.root), before, output)
        return output

    def sync(self, *args, agent="codex", dest=None, source=REPO, **opts):
        return self.cli(SYNC, source, "--dest", dest or self.dest, "--agent", agent, *args, **opts)

    def small_pack(self):
        pack = self.root / "pack"
        original = pack / self.sample
        variant = pack / "profiles/lean" / self.sample
        header = f"---\nname: {self.sample}\ndescription: Diagnose a problem.\n---\n"
        for path, instructions in ((original, "Detailed instructions."), (variant, "Brief instructions.")):
            path.mkdir(parents=True)
            (path / "SKILL.md").write_text(header + instructions + "\n")
        (original / "agents").mkdir()
        (variant / "agents").symlink_to("../../../rb-diagnose/agents", target_is_directory=True)
        self.sync("--profile", "lean", "--list", source=pack, readonly=True)
        return pack, original, variant

    def test_changed_trigger_empty_body_or_symlinked_instructions_block_lean(self):
        pack, original, variant = self.small_pack()
        path = variant / "SKILL.md"
        content = path.read_text()
        for changed in (content.replace("Diagnose a problem.", "Handle anything."),
                        content.replace("Brief instructions.", " ")):
            path.write_text(changed)
            self.sync("--profile", "lean", source=pack, readonly=True, ok=False)
        path.unlink()
        path.symlink_to(original / "SKILL.md")
        self.sync("--profile", "lean", source=pack, readonly=True, ok=False)
        self.sync("--profile", "guided", "--list", source=pack, readonly=True)

    def test_missing_or_redirected_resources_fail_before_copy_or_link(self):
        pack, original, variant = self.small_pack()
        link = variant / "agents"
        link.unlink()
        self.sync("--profile", "lean", source=pack, readonly=True, ok=False)
        for target in (original / "agents", "../../../pre-6.3", "../../../rb-diagnose"):
            link.symlink_to(target, target_is_directory=True)
            for mode in ("symlink", "copy"):
                self.sync("--profile", "lean", "--mode", mode, source=pack, readonly=True, ok=False)
            link.unlink()

    def test_constrained_instructions_must_come_from_canonical_directory(self):
        pack, _, variant = self.small_pack()
        name = "rb-safe-operation"
        source = pack / name
        source.mkdir()
        (source / "SKILL.md").write_text(f"---\nname: {name}\n---\nControls\n")
        self.sync("--profile", "lean", source=pack, readonly=True, ok=False)
        link = variant.parent / name
        link.symlink_to("../../rb-diagnose")
        self.sync("--profile", "lean", source=pack, readonly=True, ok=False)
        link.unlink()
        link.symlink_to("../../rb-safe-operation")
        self.sync("--profile", "lean", "--dry-run", source=pack, readonly=True)
        (source / "SKILL.md").write_text(f"---\nname: {name}\n---\n")
        self.sync("--profile", "lean", source=pack, readonly=True, ok=False)

    def test_implicit_refresh_cannot_switch_an_existing_lean_install(self):
        for mode in ("symlink", "copy"):
            dest = self.root / mode
            self.sync("--profile", "lean", "--mode", mode, "--skills", self.sample, dest=dest)
            self.sync("--replace", "--mode", mode, "--skills", self.sample, dest=dest,
                      readonly=True, ok=False)
            self.sync("--profile", "guided", "--replace", "--mode", mode, "--skills", self.sample,
                      dest=dest)

    def test_refresh_after_source_update_must_identify_unknown_copy(self):
        pack, _, variant = self.small_pack()
        self.sync("--profile", "lean", "--mode", "copy", source=pack)
        with (variant / "SKILL.md").open("a") as handle:
            handle.write("New instructions.\n")
        self.sync("--mode", "copy", "--replace", source=pack, readonly=True, ok=False)
        self.sync("--profile", "lean", "--mode", "copy", "--replace", source=pack)
        self.sync("--profile", "lean", "--mode", "copy", "--check", source=pack, readonly=True)

    def test_unknown_shared_skill_cannot_bypass_profile_check(self):
        name = "rb-safe-operation"
        self.sync("--profile", "lean", "--skills", name)
        self.sync("--profile", "guided", "--skills", self.sample)
        (self.dest / name).unlink()
        (self.dest / name).mkdir()
        (self.dest / name / "SKILL.md").write_text("Unknown controls")
        self.sync("--profile", "lean", "--replace", "--skills", self.sample,
                  ok=False, readonly=True)

    def test_lock_duplicate_selection_and_overlap_fail_without_writing(self):
        self.sync("--profile", "lean", "--skills", self.sample, self.sample, ok=False, readonly=True)
        pack, _, variant = self.small_pack()
        self.sync("--profile", "lean", source=pack, dest=pack / "pre-6.3", ok=False, readonly=True)
        self.sync(source=variant.parent, ok=False, readonly=True)
        (self.dest / ".rb-profile-switch.lock").mkdir(parents=True)
        self.sync("--profile", "lean", ok=False, readonly=True)

    def test_preview_list_and_check_do_not_install(self):
        for profile in ("guided", "lean"):
            base = REPO if profile == "guided" else LEAN
            out = self.sync("--profile", profile, "--list", readonly=True)
            self.assertEqual([line.split("\t")[0] for line in out.splitlines()], self.names)
            self.assertIn(str(base / self.sample), out)
            preview = self.sync("--profile", profile, "--dry-run", readonly=True)
            self.assertIn(str(base / self.sample), preview)
            self.sync("--profile", profile, "--check", ok=False, readonly=True)
            for arg in ("--dry-run", "--replace", "--list"):
                self.sync("--check", arg, "--profile", profile, ok=False, readonly=True)
        self.sync("--profile", "guess", ok=False, readonly=True)
        self.assertFalse(self.dest.exists())

    def test_default_and_switch_keep_exactly_one_version_and_backups(self):
        self.sync()
        for name in self.names:
            self.assertEqual((self.dest / name).resolve(), REPO / name)
        self.sync("--profile", "lean", "--check", ok=False, readonly=True)
        self.sync("--profile", "lean", ok=False, readonly=True)
        self.sync("--profile", "lean", "--replace", "--dry-run", readonly=True)
        self.sync("--profile", "lean", "--replace")
        for name in self.names:
            path = self.dest / name
            self.assertTrue(path.is_symlink())
            self.assertEqual(path.resolve(strict=True), (LEAN / name).resolve(strict=True))
            for asset in ["agents/openai.yaml", "evals/eval-plan.json"]:
                self.assertTrue((path / asset).samefile(REPO / name / asset))
        backup = list((self.dest / ".skill-backups").glob(self.sample + "-*"))
        self.assertEqual([p.resolve() for p in backup], [REPO / self.sample])
        self.sync("--profile", "lean", "--check", readonly=True)
        self.sync("--profile", "lean", readonly=True)
        self.sync("--check", ok=False, readonly=True)
        self.sync("--profile", "guided", "--replace")
        self.sync("--check", readonly=True)
        self.assertEqual(len(list(self.dest.glob("rb-*"))), len(self.names))

    def test_separate_destinations_single_skills_and_partial_switch(self):
        self.sync("--skills", self.sample, "rb-language")
        self.sync("--profile", "lean", "--skills", self.sample, "--replace", ok=False, readonly=True)
        other = self.root / "independent"
        self.sync("--profile", "lean", source=REPO / self.sample, dest=other)
        self.assertEqual(list(other.iterdir()), [other / self.sample])
        self.assertEqual((other / self.sample).resolve(), LEAN / self.sample)
        self.sync("--profile", "lean", "--check", "--skills", self.sample, dest=other, readonly=True)
        self.assertEqual((self.dest / self.sample).resolve(), REPO / self.sample)
        self.sync("--profile", "lean", "--skills", "rb-nonexistent", ok=False, readonly=True)

    def test_conflict_late_in_selection_cannot_partly_install(self):
        source = self.dest / "rb-language"
        source.mkdir(parents=True)
        (source / "note").write_text("keep")
        self.sync("--profile", "lean", "--skills", self.sample, "rb-language", ok=False, readonly=True)
        self.sync("--profile", "lean", "--skills", self.sample, "rb-language", "--replace")
        self.assertEqual(next((self.dest / ".skill-backups").glob("*/note")).read_text(), "keep")

    def test_two_discovery_roots_cannot_shadow_another_profile(self):
        self.sync("--skills", self.sample, dest=self.legacy)
        report = self.sync("--profile", "lean", "--replace", dest=self.modern, readonly=True, ok=False)
        self.assertIn(str(self.legacy), report)
        self.assertFalse(self.modern.exists())
        self.sync("--profile", "lean", "--replace", dest=self.legacy)
        self.sync("--profile", "lean", "--check", dest=self.legacy, readonly=True)

    def test_two_codex_roots_cannot_switch_concurrently(self):
        sync = load_module("rb-sync-skills-repo/scripts/sync_skills_repo.py", "sync_for_two_roots")
        original = Path.rename
        attempts = []

        def during_activation(path, target):
            if path.parent.name.startswith(".rb-stage-") and path.name == self.sample:
                attempts.append(self.sync("--profile", "lean", "--skills", self.sample,
                                          dest=self.legacy, ok=False, readonly=True))
            return original(path, target)

        with mock.patch.dict(os.environ, self.env, clear=True), mock.patch.object(Path, "rename", during_activation):
            status = sync.main([str(REPO), "--agent", "codex", "--profile", "guided",
                                "--skills", self.sample, "--dest", str(self.modern)])
        self.assertEqual(status, 0)
        self.assertEqual(len(attempts), 1)
        self.assertFalse((self.legacy / self.sample).exists())
        self.sync("--profile", "guided", "--skills", self.sample, "--check", dest=self.modern, readonly=True)

    def test_claude_cannot_activate_a_second_profile_during_install(self):
        adapter = load_module("platforms/claude/install.py", "claude_for_overlap")
        original = Path.rename
        attempts = []

        def during_activation(path, target):
            if path.parent.name.startswith(".rb-claude-stage-") and path.name == self.sample:
                attempts.append(self.cli(CLAUDE, REPO, "--dest", self.dest, "--profile", "lean",
                                         "--skills", "rb-language", ok=False, readonly=True))
            return original(path, target)

        with mock.patch.object(Path, "rename", during_activation):
            adapter.install(REPO, self.dest, names=[self.sample], instruction_profile="guided")
        self.assertEqual(len(attempts), 1)
        self.assertFalse((self.dest / "rb-language").exists())
        self.sync("--check", "--profile", "guided", "--skills", self.sample, agent="claude", readonly=True)

    def test_copy_is_standalone_and_drift_is_detected(self):
        flags = ("--profile", "lean", "--mode", "copy", "--skills", "rb-context-tokens")
        self.sync(*flags)
        installed = self.dest / "rb-context-tokens"
        self.assertFalse(installed.is_symlink())
        self.assertFalse(any(p.is_symlink() for p in installed.rglob("*")))
        self.assertTrue((installed / "scripts/report_context_tokens.py").is_file())
        self.sync(*flags, "--check", readonly=True)
        (installed / "scripts/report_context_tokens.py").write_text("drift")
        self.sync(*flags, "--check", ok=False, readonly=True)

    def test_full_project_setup_and_check_use_the_selected_profile(self):
        for agent in ("codex", "claude"):
            dest = self.root / agent
            options = ["--agent", agent, "--target", self.project, "--pack-root", REPO, "--dest", dest]
            self.cli(SETUP, *options, "--profile", "lean", "--check", ok=False, readonly=True)
            self.cli(SETUP, *options, "--profile", "lean")
            self.cli(SETUP, *options, "--profile", "lean", "--check", readonly=True)
            self.cli(SETUP, *options, "--profile", "guided", "--check", ok=False, readonly=True)
            self.assertTrue((self.project / "CONTEXT.md").is_file())
        self.assertTrue((self.project / "CLAUDE.md").is_file())

    def test_lean_claude_retains_host_override_manual_policy_and_review(self):
        self.sync("--profile", "lean", "--dry-run", agent="claude", readonly=True)
        self.sync("--profile", "lean", agent="claude")
        self.cli(CLAUDE, REPO, "--profile", "lean", "--dest", self.dest, "--check", readonly=True)
        self.sync("--profile", "lean", "--check", agent="claude", readonly=True)
        self.assertEqual(len(list(self.dest.glob("rb-*"))), 31)
        self.assertFalse((self.dest / "rb-safe-operation").exists())
        self.assertNotIn("gpt-6.2-sol", (self.dest / "rb-delegate/SKILL.md").read_text())
        self.assertIn("disable-model-invocation: true", (self.dest / "rb-simplify-language/SKILL.md").read_text())
        review = self.dest / "rb-write-skill/references/claude-language-review/SKILL.md"
        self.assertEqual(review.read_bytes(), (LEAN / "rb-simplify-language/SKILL.md").read_bytes())
        self.assertIn("references/claude-language-review/SKILL.md", (self.dest / "rb-write-skill/SKILL.md").read_text())
        current = self.dest / self.sample / "SKILL.md"
        self.assertTrue(current.read_text().endswith((LEAN / self.sample / "SKILL.md").read_text().split("---\n", 2)[2]))
        self.cli(CLAUDE, REPO, "--dest", self.dest, "--check", ok=False, readonly=True)
        self.sync("--profile", "guided", "--skills", self.sample, agent="claude", ok=False, readonly=True)
        self.sync("--profile", "guided", agent="claude")
        self.cli(CLAUDE, REPO, "--dest", self.dest, "--check", readonly=True)
        current.write_text("Local changes")
        self.sync("--profile", "lean", agent="claude", ok=False, readonly=True)

    def test_unrecognised_unselected_copy_cannot_mix_profiles(self):
        self.sync("--mode", "copy", "--skills", self.sample)
        local = self.dest / self.sample / "SKILL.md"
        local.write_text(local.read_text() + "\nLocal note\n")
        self.sync("--profile", "lean", "--skills", "rb-language", ok=False, readonly=True)
        self.assertFalse((self.dest / "rb-language").exists())

    def test_unmarked_claude_skill_cannot_be_mixed_into_another_profile(self):
        self.sync("--skills", self.sample, agent="claude")
        marker = self.dest / self.sample / ".rb-claude-install.json"
        marker.unlink()
        for content in (None, "{", '{"instruction_profile": "lean"}'):
            if content is not None:
                marker.write_text(content)
            self.sync("--profile", "lean", "--skills", "rb-language", agent="claude",
                      ok=False, readonly=True)

    def test_overlap_cannot_overwrite_a_planned_backup(self):
        sync = load_module("rb-sync-skills-repo/scripts/sync_skills_repo.py", "sync_for_overlap")
        self.sync("--skills", self.sample)
        candidate = sync.candidate_from_dir(LEAN / self.sample, False)
        options = sync.build_parser().parse_args([str(REPO), "--profile", "lean", "--replace"])
        external = self.root / "personal"
        external.mkdir()
        original = Path.symlink_to

        def overlap(path, target, **kwargs):
            original(path, target, **kwargs)
            if path.parent.name.startswith(".rb-stage-"):
                moved = self.dest / self.sample
                moved.rename(self.root / "first-link")
                original(moved, external, target_is_directory=True)

        with mock.patch.object(Path, "symlink_to", overlap), self.assertRaisesRegex(ValueError, "changed"):
            sync.sync_candidates([candidate], self.dest, options, managed=True)
        self.assertEqual((self.dest / self.sample).resolve(), external)
        self.assertEqual((self.root / "first-link").resolve(), REPO / self.sample)

    def test_simultaneous_updates_cannot_choose_the_same_backup(self):
        sync = load_module("rb-sync-skills-repo/scripts/sync_skills_repo.py", "sync_for_reservation")
        target = self.dest / self.sample
        first = sync.backup_path_for(target, self.dest / ".skill-backups")
        second = sync.backup_path_for(target, self.dest / ".skill-backups")
        self.assertNotEqual(first, second)

    def test_generic_copy_keeps_relative_resources(self):
        source = self.root / "generic"
        skill = source / "sample"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text("---\nname: sample\n---\nBody\n")
        (skill / "asset").write_text("plain")
        (skill / "resource").symlink_to("asset")
        self.sync("--mode", "copy", source=source)
        self.sync("--mode", "copy", "--check", source=source, readonly=True)
        self.assertEqual((self.dest / "sample/resource").read_text(), "plain")
        self.assertFalse((self.dest / "sample/resource").is_symlink())

    def test_failed_switch_restores_all_prior_links(self):
        sync = load_module("rb-sync-skills-repo/scripts/sync_skills_repo.py", "rb_sync_for_rollback")
        self.sync("--skills", self.sample, "rb-language")
        candidates = [sync.candidate_from_dir(LEAN / name, False) for name in [self.sample, "rb-language"]]
        options = sync.build_parser().parse_args([str(REPO), "--profile", "lean", "--replace"])
        original = Path.rename

        def fail_second(path, target):
            if path.parent.name.startswith(".rb-stage-") and path.name == "rb-language":
                raise OSError("second activation failed")
            return original(path, target)

        with mock.patch.object(Path, "rename", fail_second), self.assertRaisesRegex(OSError, "second activation"):
            sync.sync_candidates(candidates, self.dest, options, managed=True)
        for name in (self.sample, "rb-language"):
            self.assertEqual((self.dest / name).resolve(strict=True), REPO / name)
        self.assertFalse(any(self.dest.glob(".rb-stage-*")))

    def test_unknown_pack_cannot_silently_use_guided_instead_of_lean(self):
        pack = self.root / "foreign"
        folder = pack / "rb-other"
        folder.mkdir(parents=True)
        (folder / "SKILL.md").write_text("---\nname: rb-other\n---\nText\n")
        self.sync("--profile", "lean", source=pack, ok=False, readonly=True)
        self.sync("--profile", "lean", source=pack, agent="claude", ok=False, readonly=True)

    def test_legacy_pack_rejects_lean_before_running_legacy_helpers(self):
        pack = self.root / "legacy"
        (pack / "scripts").mkdir(parents=True)
        (pack / "skills").mkdir()
        for name in ("install_global_skills", "install_local_pack", "audit_skill_visibility"):
            (pack / "scripts" / (name + ".py")).write_text("open('called', 'w').close()")
        self.cli(SETUP, "--pack-root", pack, "--target", self.project, "--profile", "lean",
                 ok=False, readonly=True)


if __name__ == "__main__":
    unittest.main()
