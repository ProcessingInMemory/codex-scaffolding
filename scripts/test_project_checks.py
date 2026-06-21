import contextlib
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch


MODULE_PATH = Path(__file__).resolve().parent.parent / ".codex" / "hooks" / "run_project_checks.py"


def load_module():
    spec = importlib.util.spec_from_file_location("run_project_checks", MODULE_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def write_config(root: Path, checks: list[dict]):
    config_dir = root / ".codex"
    config_dir.mkdir()
    (config_dir / "project-checks.json").write_text(
        json.dumps({"checks": checks}), encoding="utf-8"
    )


class ProjectChecksTest(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_missing_config_is_a_successful_noop(self):
        module = load_module()
        output = io.StringIO()
        error = io.StringIO()

        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(error):
            result = module.run_checks(self.root)

        self.assertEqual(result, 0)
        self.assertEqual(output.getvalue(), "")
        self.assertEqual(error.getvalue(), "")

    def test_empty_checks_are_a_successful_noop(self):
        module = load_module()
        write_config(self.root, [])
        output = io.StringIO()
        error = io.StringIO()

        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(error):
            result = module.run_checks(self.root)

        self.assertEqual(result, 0)
        self.assertEqual(output.getvalue(), "")
        self.assertEqual(error.getvalue(), "")

    def test_runs_checks_in_order_from_repository_root(self):
        module = load_module()
        write_config(
            self.root,
            [
                {"name": "lint", "command": "tool lint"},
                {"name": "test", "command": "tool test"},
            ],
        )

        with patch.object(module.subprocess, "run") as run:
            run.side_effect = [MagicMock(returncode=0), MagicMock(returncode=0)]
            self.assertEqual(module.run_checks(self.root), 0)

        self.assertEqual(
            [call.args[0] for call in run.call_args_list], ["tool lint", "tool test"]
        )
        self.assertTrue(all(call.kwargs["cwd"] == self.root for call in run.call_args_list))
        self.assertTrue(all(call.kwargs["capture_output"] for call in run.call_args_list))
        self.assertTrue(all(call.kwargs["text"] for call in run.call_args_list))

    def test_stops_at_first_failed_check(self):
        module = load_module()
        write_config(
            self.root,
            [
                {"name": "lint", "command": "tool lint"},
                {"name": "test", "command": "tool test"},
            ],
        )

        with patch.object(module.subprocess, "run") as run:
            run.return_value = MagicMock(returncode=7)
            self.assertEqual(module.run_checks(self.root), 2)

        run.assert_called_once()

    def test_windows_command_overrides_default(self):
        module = load_module()
        write_config(
            self.root,
            [
                {
                    "name": "test",
                    "command": "./gradlew test",
                    "commandWindows": "gradlew.bat test",
                }
            ],
        )

        with patch.object(module.os, "name", "nt"), patch.object(module.subprocess, "run") as run:
            run.return_value = MagicMock(returncode=0)
            self.assertEqual(module.run_checks(self.root), 0)

        self.assertEqual(run.call_args.args[0], "gradlew.bat test")
        self.assertTrue(run.call_args.kwargs["capture_output"])
        self.assertTrue(run.call_args.kwargs["text"])

    def test_child_output_is_redirected_to_stderr(self):
        module = load_module()
        write_config(self.root, [{"name": "lint", "command": "tool lint"}])
        output = io.StringIO()
        error = io.StringIO()

        with patch.object(module.subprocess, "run") as run:
            run.return_value = MagicMock(
                returncode=0, stdout="child stdout\n", stderr="child stderr\n"
            )
            with contextlib.redirect_stdout(output), contextlib.redirect_stderr(error):
                result = module.run_checks(self.root)

        self.assertEqual(result, 0)
        self.assertEqual(output.getvalue(), "")
        self.assertEqual(error.getvalue(), "child stdout\nchild stderr\n")

    def test_invalid_check_without_command_fails(self):
        module = load_module()
        write_config(self.root, [{"name": "test"}])
        error = io.StringIO()
        output = io.StringIO()

        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(error):
            result = module.run_checks(self.root)

        self.assertEqual(result, 2)
        self.assertIn("missing command", error.getvalue())
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
