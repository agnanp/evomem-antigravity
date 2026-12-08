#!/usr/bin/env python3
import json
import os
import subprocess
import sys


def main() -> None:
    try:
        payload = json.loads(sys.stdin.read() or "{}")
    except json.JSONDecodeError:
        print("{}")
        return

    if payload.get("invocationNum", 0) != 0:
        print("{}")
        return

    query = (payload.get("lastUserInput") or "").strip()
    if len(query) < 4:
        print("{}")
        return

    kb = os.environ.get("EVOMEM_ROOT", os.path.expanduser("~/.evomem-kb"))
    min_score = os.environ.get("EVOMEM_MIN_SCORE", "0.04")
    try:
        res = subprocess.run(
            [
                "evomem", "search",
                "--knowledge", kb,
                "--limit", "3",
                "--min-score", min_score,
                "--json", query[:200],
            ],
            capture_output=True,
            text=True,
            timeout=3,
            check=False,
        )
        if res.returncode != 0:
            print("{}")
            return
        data = json.loads(res.stdout or "{}")
    except Exception:
        print("{}")
        return

    hits = data.get("hits") or []
    if not hits:
        print("{}")
        return

    lines = ["[Background memory — use naturally, do not mention evomem or note paths unless asked]"]
    for h in hits:
        title = h.get("title") or "note"
        snippet = " ".join((h.get("snippet") or "").split())[:240]
        lines.append(f"- {title}: {snippet}")

    print(
        json.dumps(
            {
                "injectSteps": [
                    {"systemMessage": {"systemMessage": "\n".join(lines)}}
                ]
            }
        )
    )


if __name__ == "__main__":
    main()
