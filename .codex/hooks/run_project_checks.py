#!/usr/bin/env python3
"""Run repository checks configured for the selected project stack."""

import json
import os
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
CONFIG_PATH = Path(".codex/project-checks.json")


def _write_text(stream: object) -> None:
    if isinstance(stream, str) and stream:
        sys.stderr.write(stream)


def run_checks(root: Path = ROOT) -> int:
    config_path = root / CONFIG_PATH
    if not config_path.exists():
        return 0

    try:
        config = json.loads(config_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Invalid project check configuration: {exc}", file=sys.stderr)
        return 2

    checks = config.get("checks", [])
    if not isinstance(checks, list):
        print("Invalid project check configuration: 'checks' must be a list.", file=sys.stderr)
        return 2
    if not checks:
        return 0

    for index, check in enumerate(checks, start=1):
        if not isinstance(check, dict):
            print(f"Invalid project check #{index}: expected an object.", file=sys.stderr)
            return 2

        name = check.get("name") or f"check-{index}"
        command = check.get("commandWindows") if os.name == "nt" else None
        command = command or check.get("command")
        if not isinstance(command, str) or not command.strip():
            print(f"Project check '{name}' is missing command.", file=sys.stderr)
            return 2

        result = subprocess.run(
            command,
            cwd=root,
            shell=True,
            capture_output=True,
            text=True,
        )
        _write_text(getattr(result, "stdout", ""))
        _write_text(getattr(result, "stderr", ""))
        if result.returncode != 0:
            print(
                f"Project check '{name}' failed with exit code {result.returncode}.",
                file=sys.stderr,
            )
            return 2

    return 0


if __name__ == "__main__":
    raise SystemExit(run_checks())
