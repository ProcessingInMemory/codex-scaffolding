import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


class HooksConfigTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = json.loads(
            (ROOT / ".codex" / "hooks.json").read_text(encoding="utf-8")
        )

    def test_windows_commands_do_not_use_posix_substitution(self):
        for groups in self.config["hooks"].values():
            for group in groups:
                for hook in group["hooks"]:
                    command = hook.get("commandWindows", "")
                    self.assertNotIn("$(", command)

    def test_command_hooks_have_windows_overrides(self):
        for groups in self.config["hooks"].values():
            for group in groups:
                for hook in group["hooks"]:
                    if hook.get("type") == "command":
                        self.assertTrue(hook.get("commandWindows"))


if __name__ == "__main__":
    unittest.main()
