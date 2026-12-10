import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


SKILLS = Path(__file__).resolve().parents[1] / "plugins" / "gsoc-contributor" / "skills"


def load_helper(skill, name):
    path = SKILLS / skill / "scripts" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class IssueHunterTests(unittest.TestCase):
    def test_reference_matches_only_the_repo_and_issue(self):
        hunter = load_helper("gsoc-issue-hunter", "issue_hunter")
        self.assertTrue(hunter.owns_reference("See owner/repo#42 or #42.", "owner/repo", 42))
        self.assertFalse(hunter.owns_reference("See another-owner/repo#42 or #420.", "owner/repo", 42))
        self.assertFalse(hunter.owns_reference("See #42abc.", "owner/repo", 42))

    def test_discovery_tracks_overlapping_paths_and_samples_unlabeled_issues(self):
        hunter = load_helper("gsoc-issue-hunter", "issue_hunter")
        labeled, unlabeled = {"number": 1}, {"number": 2}
        pages = [({"items": [labeled]}, False), ({"items": [labeled, unlabeled]}, True)]
        with patch.object(hunter, "get", side_effect=pages) as get:
            results, coverage = hunter.discover("owner/repo", 2, 90, [], ["beginner", "easy"], [])
        self.assertIn('label:"beginner","easy"', get.call_args_list[0].kwargs["q"])
        self.assertEqual(results[0]["discovery_paths"], ["newcomer-labels", "open-unassigned"])
        self.assertEqual(results[1]["discovery_paths"], ["open-unassigned"])
        self.assertTrue(coverage["open-unassigned"]["limited_or_incomplete"])

    def test_draft_overlap_and_incomplete_scan_remain_visible(self):
        hunter = load_helper("gsoc-issue-hunter", "issue_hunter")
        issue = {"number": 1, "title": "Fix", "html_url": "issue", "state": "open", "updated_at": "now"}
        draft = {"title": "Fix #1", "html_url": "pr", "draft": True}
        overlapping = hunter.inspect(issue, "a/b", [], [draft], False)
        self.assertEqual(overlapping["status"], "possible-overlap")
        self.assertTrue(overlapping["open_pr_references"][0]["draft"])
        incomplete = hunter.inspect(issue, "a/b", [], [], False)
        self.assertEqual(incomplete["status"], "incomplete-check")


class MonitorTests(unittest.TestCase):
    def test_preview_never_consumes_changes_or_seeds_state(self):
        monitor = load_helper("gsoc-monitor", "monitor")
        first = [("pr", {"state": "open"}, [{"id": "old"}])]
        second = [("pr", {"state": "closed"}, [{"id": "old"}, {"id": "new"}])]
        with tempfile.TemporaryDirectory() as directory:
            state = Path(directory) / "watch #state.sqlite"
            self.assertEqual(monitor.store_changes(state, first, "1", preview=True)["baseline"], ["pr"])
            self.assertFalse(state.exists())
            monitor.store_changes(state, first, "1")
            before = state.read_bytes()
            preview = monitor.store_changes(state, second, "2", preview=True)
            self.assertEqual(state.read_bytes(), before)
            self.assertEqual(preview, monitor.store_changes(state, second, "2"))
            self.assertEqual(preview["changes"][0]["events"], [{"id": "new"}])
            self.assertFalse(monitor.store_changes(state, first, "1")["changes"])
            self.assertFalse(monitor.store_changes(state, second, "3")["changes"])


class WorkspaceTests(unittest.TestCase):
    def test_handoff_adds_to_v2_layout_without_overwriting_notes(self):
        workspace = load_helper("gsoc-intelligence", "init_workspace")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            notes = root / "issues.md"
            config = root / "watchlist.json"
            notes.write_text("A contributor's notes\n")
            config.write_text('{"repositories": ["a/b"]}')
            result = workspace.initialize(root)
            self.assertIn("handoff.md", result["created"])
            self.assertFalse(workspace.initialize(root)["created"])
            self.assertEqual(notes.read_text(), "A contributor's notes\n")
            self.assertEqual(json.loads(config.read_text()), {"repositories": ["a/b"]})


if __name__ == "__main__":
    unittest.main()
