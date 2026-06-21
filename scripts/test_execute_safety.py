import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock


MODULE_PATH = Path(__file__).resolve().parent / "execute.py"


def load_module():
    spec = importlib.util.spec_from_file_location("execute", MODULE_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ExecuteSafetyTest(unittest.TestCase):
    def setUp(self):
        self.module = load_module()
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.phase_dir = self.root / "phases" / "sample"
        self.phase_dir.mkdir(parents=True)
        self.index_file = self.phase_dir / "index.json"
        self.executor = self.module.StepExecutor.__new__(self.module.StepExecutor)
        self.executor._root = str(self.root)
        self.executor._index_file = self.index_file

    def tearDown(self):
        self.temp_dir.cleanup()

    def write_index(self, documents=None):
        self.index_file.write_text(
            json.dumps(
                {
                    "project": "Example",
                    "phase": "sample",
                    "documents": documents or [],
                    "steps": [],
                }
            ),
            encoding="utf-8",
        )

    def test_dirty_worktree_is_rejected(self):
        self.executor._run_git = MagicMock(
            return_value=MagicMock(returncode=0, stdout="?? personal.txt\n", stderr="")
        )

        with self.assertRaises(SystemExit) as raised:
            self.executor._ensure_clean_worktree()

        self.assertEqual(raised.exception.code, 1)

    def test_clean_worktree_is_accepted(self):
        self.executor._run_git = MagicMock(
            return_value=MagicMock(returncode=0, stdout="", stderr="")
        )

        self.executor._ensure_clean_worktree()

    def test_only_selected_documents_are_loaded(self):
        (self.root / "AGENTS.md").write_text("# Rules", encoding="utf-8")
        docs = self.root / "docs"
        docs.mkdir()
        (docs / "ARCHITECTURE.md").write_text("architecture-content", encoding="utf-8")
        (docs / "UI_GUIDE.md").write_text("ui-content", encoding="utf-8")
        self.write_index(["docs/ARCHITECTURE.md"])

        result = self.executor._load_guardrails()

        self.assertIn("architecture-content", result)
        self.assertNotIn("ui-content", result)

    def test_missing_selected_document_is_rejected(self):
        self.write_index(["docs/MISSING.md"])

        with self.assertRaises(SystemExit) as raised:
            self.executor._load_guardrails()

        self.assertEqual(raised.exception.code, 1)


if __name__ == "__main__":
    unittest.main()
