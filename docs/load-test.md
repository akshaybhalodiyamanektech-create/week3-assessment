# Load test, 30 Dec 2026

Claude Code 2.1.358 was started in the repo root with `/check-changes money`. The `InstructionsLoaded` hook wrote this log:

```
session_start      .claude/rules/security.md        trigger: -
session_start      CLAUDE.md                        trigger: -
nested_traversal   api/CLAUDE.md                    trigger: api/orders.py
nested_traversal   web/CLAUDE.md                    trigger: web/format.js
path_glob_match    .claude/rules/testing.md         trigger: api/tests/test_orders.py
path_glob_match    .claude/rules/migrations.md      trigger: api/migrations/001_create_orders.sql
```

- The root CLAUDE.md and the rule without `paths` loaded at the start.
- Each folder CLAUDE.md loaded only when a file in that folder was read.
- Each path rule loaded only when a matching file was read.
- `/check-changes` filled in the argument (`money`), `git status` and `git diff` before the prompt was sent.

**Limit of this test:** the machine was not signed in to Claude, so a small local script stood in for the model and asked Claude Code to read one file at a time. This proves which files load and when. It does not show how well Claude follows the rules or the report that `/check-changes` writes. Run the "Try the setup" steps in the README for that.
