#!/usr/bin/env python3
"""Block obviously destructive shell commands before Codex runs them."""

import json
import os
import re
import sys

DANGEROUS_COMMAND = re.compile(
    r"rm\s+-rf|git\s+push\s+--force|git\s+reset\s+--hard|DROP\s+TABLE",
    re.IGNORECASE,
)


def _flatten(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from _flatten(item)
    elif isinstance(value, list):
        for item in value:
            yield from _flatten(item)


def main() -> int:
    candidates = []
    stdin = sys.stdin.read()
    if stdin:
        candidates.append(stdin)
        try:
            candidates.extend(_flatten(json.loads(stdin)))
        except json.JSONDecodeError:
            pass

    for key, value in os.environ.items():
        if "TOOL" in key.upper() or "COMMAND" in key.upper():
            candidates.append(value)

    if any(DANGEROUS_COMMAND.search(candidate) for candidate in candidates):
        print("BLOCKED: 위험한 명령어가 감지되었습니다.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
