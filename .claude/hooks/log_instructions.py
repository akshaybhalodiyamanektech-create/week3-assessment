"""Log which CLAUDE.md and rules files Claude Code loads, and why."""
import json
import os
import sys
from pathlib import Path

event = json.load(sys.stdin)
root = Path(os.environ.get("CLAUDE_PROJECT_DIR", ".")).resolve()


def short(path):
    if not path:
        return "-"
    try:
        return str(Path(path).resolve().relative_to(root))
    except ValueError:
        return "(outside repo) " + Path(path).name


line = f"{event.get('load_reason', '?'):18} {short(event.get('file_path')):32} trigger: {short(event.get('trigger_file_path'))}\n"
with open(root / ".claude" / "instructions-loaded.log", "a", encoding="utf-8") as log:
    log.write(line)
