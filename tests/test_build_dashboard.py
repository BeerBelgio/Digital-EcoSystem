"""Deterministic regressions for Control Room; fixtures never touch product workspaces."""
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "build_dashboard.py"
READER = ROOT / "scripts" / "read_activity.py"


def module_at(script):
    spec = importlib.util.spec_from_file_location("dashboard_under_test", script)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def action(tid="TEST-001", kind="immediata", state="TO_PREPARE", owner="ECHO", priority="MEDIUM"):
    suffix = f" · **Priorità:** {priority}" if priority is not None else ""
    return (f"## Azione {kind} — {tid} / Work\n"
            f"- **Owner:** {owner} · **Stato:** {state}{suffix}.\n"
            "- **Input:** Identified fixture; gate BLOCKED remains BLOCKED.\n")


class DashboardTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="des-b1-test-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "scripts").mkdir()
        self.script = self.root / "scripts" / "build_dashboard.py"
        self.script.write_bytes(SCRIPT.read_bytes())
        self.folder = self.root / "PROJECTS" / "sample"
        self.folder.mkdir(parents=True)
        self.status = {
            "project": "Example", "observed_at": "2026-11-13", "phase": "CANDIDATE",
            "work_state": "TO_PREPARE", "next_owner": "ECHO", "priority": "MEDIUM",
            "effort": "S", "build_ref": "Identified candidate, gate BLOCKED",
            "material_ref": "fixture", "next_action": "TEST-001 — Work",
            "blocked_by": "Gate BLOCKED; not a project pause",
        }
        self.write_status()
        self.next = self.folder / "NEXT-STEPS.md"
        self.next.write_text(action(), encoding="utf-8")
        (self.folder / "CHANGELOG.md").write_text("## 2026-11-13\n- First result.\n", encoding="utf-8")
        self.readme = self.root / "README.md"
        self.readme.write_text("# Fixture\n\n<!-- DES:DASHBOARD:START -->\nold output\n<!-- DES:DASHBOARD:END -->\n", encoding="utf-8")
        self.module = module_at(self.script)

    def write_status(self):
        text = "---\n" + "\n".join(f"{key}: {json.dumps(value)}" for key, value in self.status.items())
        (self.folder / "STATUS.md").write_text(text + "\n---\n\n# Status\n", encoding="utf-8")

    def parse(self):
        status = self.module.status_data((self.folder / "STATUS.md").read_text(encoding="utf-8"), "STATUS")
        return self.module.tasks_data(self.next.read_text(encoding="utf-8"), "NEXT-STEPS", status)

    def run_cli(self, *args, cwd=None):
        return subprocess.run([sys.executable, "-B", str(self.script), *args],
                              cwd=cwd or self.root, text=True, capture_output=True)

    def assert_invalid_preserves_readme(self):
        before = self.readme.read_bytes()
        for args in ((), ("--check",)):
            with self.subTest(args=args):
                result = self.run_cli(*args)
                self.assertNotEqual(result.returncode, 0, result.stdout)
                self.assertEqual(self.readme.read_bytes(), before)

    def test_open_backlog_and_unknown_priority_are_visible_without_inheritance(self):
        self.next.write_text(action() + "\n" + action("COT-003", "in coda", priority=None)
                             + "\n" + action("COT-004", "in coda", priority=None,
                                           owner="ECHO → CODEX, solo dopo esito COT-002 e mandato mirato"),
                             encoding="utf-8")
        tasks = self.parse()
        self.assertEqual([t["id"] for t in tasks], ["TEST-001", "COT-003", "COT-004"])
        self.assertEqual(tasks[1]["priority"], "UNVERIFIED")
        self.assertEqual(tasks[1]["owner"], "ECHO")
        self.assertEqual(tasks[2]["priority"], "UNVERIFIED")
        self.assertIn("solo dopo esito COT-002", tasks[2]["owner"])

    def test_malformed_heading_fails_and_preserves_output(self):
        self.next.write_text(action().replace("TEST-001 /", "BROKEN /"), encoding="utf-8")
        self.assert_invalid_preserves_readme()

    def test_legacy_unstructured_backlog_is_not_silently_ignored(self):
        self.next.write_text(action() + "\n" + action("TEST-002", "in coda").replace("Azione in coda", "In coda"), encoding="utf-8")
        self.assert_invalid_preserves_readme()

    def test_unknown_heading_with_task_metadata_is_rejected(self):
        self.next.write_text(action() + "\n" + action("TEST-002", "in coda").replace("Azione in coda", "Attività futura"), encoding="utf-8")
        self.assert_invalid_preserves_readme()

    def test_wrong_heading_level_is_rejected(self):
        self.next.write_text(action().replace("## Azione", "### Azione"), encoding="utf-8")
        self.assert_invalid_preserves_readme()

    def test_completed_project_cannot_hide_metadata_in_preamble(self):
        self.status.update(phase="FINAL", work_state="COMPLETED")
        self.write_status()
        self.next.write_text("- **Owner:** ECHO · **Stato:** TO_PREPARE · **Priorità:** MEDIUM.\n", encoding="utf-8")
        self.assert_invalid_preserves_readme()

    def test_duplicate_id_in_same_project_is_rejected(self):
        self.next.write_text(action() + "\n" + action(kind="in coda"), encoding="utf-8")
        self.assert_invalid_preserves_readme()

    def test_duplicate_id_across_projects_is_rejected(self):
        other = self.root / "PROJECTS" / "other"
        shutil.copytree(self.folder, other)
        self.assert_invalid_preserves_readme()

    def test_missing_metadata_cannot_borrow_from_later_section(self):
        self.next.write_text("## Azione immediata — TEST-001 / Missing\n\n## Notes\n"
                             "- **Owner:** ECHO · **Stato:** TO_PREPARE · **Priorità:** MEDIUM.\n", encoding="utf-8")
        self.assert_invalid_preserves_readme()

    def test_unknown_state_is_rejected(self):
        self.next.write_text(action(state="INVENTED"), encoding="utf-8")
        self.assert_invalid_preserves_readme()

    def test_unknown_priority_is_rejected(self):
        self.next.write_text(action(priority="URGENT"), encoding="utf-8")
        self.assert_invalid_preserves_readme()

    def test_duplicate_status_key_is_rejected(self):
        status = self.folder / "STATUS.md"
        text = status.read_text(encoding="utf-8").replace('priority: "MEDIUM"', 'priority: "MEDIUM"\npriority: "HIGH"')
        status.write_text(text, encoding="utf-8")
        self.assert_invalid_preserves_readme()

    def test_primary_state_priority_owner_and_id_must_match_status(self):
        for replacement in ({"state": "IN_CODEX"}, {"priority": "HIGH"}, {"owner": "MATTE"}, {"tid": "TEST-002"}):
            with self.subTest(replacement=replacement):
                self.next.write_text(action(**replacement), encoding="utf-8")
                self.assert_invalid_preserves_readme()

    def test_composite_conditional_owner_is_preserved(self):
        owner = "ECHO → CODEX, solo dopo esito e mandato mirato"
        self.next.write_text(action(owner=owner), encoding="utf-8")
        self.assertEqual(self.parse()[0]["owner"], owner)

    def test_fenced_examples_are_not_actions_or_metadata(self):
        fence = chr(96) * 3
        self.next.write_text(action() + "\n## Notes\n" + fence + "md\n" +
                             action("TEST-002", "in coda").replace("Azione in coda", "Broken action") +
                             fence + "\n", encoding="utf-8")
        self.assertEqual([t["id"] for t in self.parse()], ["TEST-001"])

    def test_explicit_historical_sections_are_not_new_tasks(self):
        self.next.write_text(action() + "\n## Mandato precedente (storico)\n"
                             "- **Owner:** CODEX · **Stato:** IN_CODEX · **Priorità:** HIGH.\n", encoding="utf-8")
        self.assertEqual(len(self.parse()), 1)

    def test_done_task_does_not_promote_candidate_or_close_project(self):
        self.next.write_text(action() + "\n" + action("TEST-002", "in coda", state="DONE"), encoding="utf-8")
        self.assertEqual([t["id"] for t in self.parse()], ["TEST-001"])
        self.assertEqual(self.status["phase"], "CANDIDATE")
        self.assertIn("gate BLOCKED", self.next.read_text(encoding="utf-8"))

    def test_final_build_does_not_hide_open_project_tasks(self):
        self.status["phase"] = "FINAL"
        self.write_status()
        self.assertEqual(len(self.parse()), 1)

    def test_done_work_scope_preserves_build_phase_and_rejects_open_tasks(self):
        for phase in ("CANDIDATE", "STAGING", "FINAL"):
            with self.subTest(phase=phase):
                self.status.update(phase=phase, work_state="DONE",
                                   next_action="Nessuna attività aperta nel perimetro documentato.")
                self.write_status()
                self.next.write_text(action(), encoding="utf-8")
                self.assert_invalid_preserves_readme()
                self.next.write_text("# Closed\n\n## Chiuso — TEST-001 / Work\n"
                                     "- **Owner:** ECHO · **Stato:** DONE · **Priorità:** MEDIUM.\n",
                                     encoding="utf-8")
                self.assertEqual(self.parse(), [])
                current = self.module.status_data((self.folder / "STATUS.md").read_text(encoding="utf-8"), "STATUS")
                self.assertEqual(current["phase"], phase)
                self.assertEqual(self.run_cli().returncode, 0)
                self.assertEqual(self.run_cli("--check").returncode, 0)

    def test_completed_project_requires_final_and_no_open_tasks(self):
        self.status["work_state"] = "COMPLETED"
        self.write_status()
        self.next.write_text("# Closed\n", encoding="utf-8")
        self.assert_invalid_preserves_readme()
        self.status["phase"] = "FINAL"
        self.write_status()
        self.next.write_text(action(), encoding="utf-8")
        self.assert_invalid_preserves_readme()
        self.next.write_text("# Closed\n", encoding="utf-8")
        self.assertEqual(self.parse(), [])

    def test_paused_tasks_stay_in_the_single_queue(self):
        self.next.write_text(action() + "\n" + action("TEST-002", "in pausa", state="PAUSED"), encoding="utf-8")
        self.assertEqual(len(self.parse()), 2)
        self.assertEqual(self.run_cli().returncode, 0)
        readme = self.readme.read_text(encoding="utf-8")
        queue = readme.split("## 01 / WORK QUEUE")[1].split("## 02 / PROJECT STATUS")[0]
        self.assertEqual(queue.count("| Priorità |"), 1)
        self.assertIn("TEST-002", queue)
        self.assertNotIn("### Attività in pausa", readme)

    def test_paused_project_has_explicit_primary_decision(self):
        self.status["work_state"] = "PAUSED"
        self.write_status()
        self.next.write_text(action(kind="in pausa", state="PAUSED"), encoding="utf-8")
        self.assertEqual(len(self.parse()), 1)

    def test_missing_required_file_and_bad_markers_preserve_output(self):
        required = self.folder / "CHANGELOG.md"
        required.unlink()
        self.assert_invalid_preserves_readme()
        required.write_text("## 2026-11-13\n- Result\n", encoding="utf-8")
        self.readme.write_text("# Missing markers\n", encoding="utf-8")
        self.assert_invalid_preserves_readme()

    def test_recent_activity_with_and_without_title_keeps_first_bullet(self):
        for heading in ("## 2026-11-13", "## 2026-11-13 — Explicit title"):
            with self.subTest(heading=heading):
                event = self.module.history_data(heading + "\n- First result\n- Second result\n", "Project", "link")
                self.assertEqual(event[2], "First result")

    def test_generate_is_idempotent_and_check_never_writes(self):
        self.assertNotEqual(self.run_cli("--check").returncode, 0)
        self.assertEqual(self.run_cli().returncode, 0)
        before = self.readme.read_bytes()
        timestamp = self.readme.stat().st_mtime_ns
        self.assertEqual(self.run_cli("--check").returncode, 0)
        self.assertEqual(self.run_cli().returncode, 0)
        self.assertEqual(self.readme.read_bytes(), before)
        self.assertEqual(self.readme.stat().st_mtime_ns, timestamp)

    @unittest.skipUnless(shutil.which("git"), "git required for HEAD regression")
    def test_unrelated_git_head_change_does_not_regenerate(self):
        env = dict(os.environ, GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
        def git(*args):
            return subprocess.run(["git", "-C", str(self.root), "-c", "user.name=DES fixture",
                                   "-c", "user.email=fixture@example.invalid", "-c", "core.hooksPath=/dev/null", *args],
                                  env=env, text=True, capture_output=True, check=True)
        git("init", "-q")
        note = self.root / "NOTES.txt"
        note.write_text("first\n", encoding="utf-8")
        git("add", "NOTES.txt")
        git("commit", "-qm", "fixture first HEAD")
        first = git("rev-parse", "HEAD").stdout
        self.assertEqual(self.run_cli().returncode, 0)
        before = self.readme.read_bytes()
        note.write_text("unrelated update\n", encoding="utf-8")
        git("add", "NOTES.txt")
        git("commit", "-qm", "fixture unrelated HEAD")
        self.assertNotEqual(first, git("rev-parse", "HEAD").stdout)
        self.assertEqual(self.run_cli("--check").returncode, 0)
        self.assertEqual(self.run_cli().returncode, 0)
        self.assertEqual(self.readme.read_bytes(), before)

    def test_source_change_is_detected_even_from_another_cwd(self):
        self.assertEqual(self.run_cli().returncode, 0)
        with self.next.open("a", encoding="utf-8") as stream:
            stream.write("\nAdditional source evidence.\n")
        self.assertNotEqual(self.run_cli("--check", cwd=Path(self.temp.name).parent).returncode, 0)


class CurrentDiaryTests(unittest.TestCase):
    """Integration contracts, not a second fixed inventory of projects or states."""
    def setUp(self):
        self.module = module_at(SCRIPT)

    def test_templates_have_parseable_primary_and_separate_final_reference(self):
        template = ROOT / "PROJECTS" / "_TEMPLATE"
        status = self.module.status_data((template / "STATUS.md").read_text(encoding="utf-8"), template)
        tasks = self.module.tasks_data((template / "NEXT-STEPS.md").read_text(encoding="utf-8"), template, status)
        self.assertEqual(len(tasks), 1)
        self.assertEqual(status["final_ref"], "UNVERIFIED")
        self.assertEqual(status["phase"], "UNVERIFIED")

    def current_data(self):
        projects, tasks = [], []
        for folder in sorted((ROOT / "PROJECTS").iterdir()):
            if not folder.is_dir() or folder.name.startswith("_"):
                continue
            status = self.module.status_data((folder / "STATUS.md").read_text(encoding="utf-8"), folder)
            projects.append(status)
            tasks.extend(self.module.tasks_data((folder / "NEXT-STEPS.md").read_text(encoding="utf-8"), folder, status))
        self.assertEqual(len(tasks), len({t["id"] for t in tasks}))
        return projects, tasks

    def test_current_diaries_and_relocated_reader_agree(self):
        projects, tasks = self.current_data()
        result = subprocess.run([sys.executable, "-B", str(READER)], text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        counts = json.loads(result.stdout)
        self.assertEqual(counts["activities"], len(tasks))
        self.assertEqual(counts["projects"], len(projects))
        self.assertEqual(counts["projects_with_artifact"], sum(p["build_ref"] != "UNVERIFIED" for p in projects))
        self.assertEqual(counts["projects_with_release"], sum("GitHub Release" in p["final_ref"] for p in projects))

    def test_work_queue_is_first_table_and_contains_each_open_task_once(self):
        _, tasks = self.current_data()
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        first_table = next(line for line in text.splitlines() if line.startswith("|"))
        self.assertTrue(first_table.startswith("| Priorità | Stato | ID / scheda |"), first_table)
        queue = text.split("## 01 / WORK QUEUE")[1].split("## 02 / PROJECT STATUS")[0]
        self.assertEqual(queue.count("| Priorità |"), 1)
        for task in tasks:
            self.assertEqual(queue.count("[" + task["id"] + "]("), 1)
        self.assertNotIn("### Altre attività", text)
        self.assertNotIn("### Attività in pausa", text)


if __name__ == "__main__":
    unittest.main()
