# Team Claude Code setup (sample repo)

A small order project that shows how a team can share one Claude Code setup: a CLAUDE.md hierarchy, path-specific rules and one custom slash command.

## What is where

| File | Loads when | Use it for |
| - | - | - |
| `CLAUDE.md` | Every session | Rules for the whole team |
| `.claude/rules/security.md` | Every session, because it has no `paths` | One shared topic in its own file |
| `api/CLAUDE.md` | Claude reads or edits a file in `api/` | Python rules |
| `web/CLAUDE.md` | Claude reads or edits a file in `web/` | JavaScript rules |
| `.claude/rules/testing.md` | Claude works with a test file in any folder | Test rules |
| `.claude/rules/migrations.md` | Claude works with `api/migrations/**/*.sql` | Database rules |
| `.claude/commands/check-changes.md` | You type `/check-changes` | A repeatable check before a commit |
| `CLAUDE.local.md` | Every session, only on your computer | Personal notes, ignored by git |

This table assumes Claude Code is started in the repo root.

## Why it is split this way

- **Folder CLAUDE.md or path rule?** Use a folder CLAUDE.md when the rule belongs to one folder. Use a path rule when it belongs to a file type found in several folders, such as tests in both `api/` and `web/`.
- **Files add up.** A folder CLAUDE.md is added to the root one and does not replace it, so the two must not contradict each other.
- **Guidance is not enforcement.** CLAUDE.md and rules are instructions that Claude can miss. `.claude/settings.json` holds the permission rules, such as the one that denies reading `.env`.

## Run the tests

```bash
pip install pytest
python3 -m pytest api -q
node --test web/tests/*.test.js
```

## Try the setup

Start `claude` in the repo root and accept the trust prompt.

1. Run `/context all`. Under Memory files you should see `CLAUDE.md` and `security.md`, but not the folder files yet.
2. Ask: `Read api/tests/test_orders.py and tell me which team rules apply`. `api/CLAUDE.md` and `testing.md` should load now.
3. Make a small change in `api/orders.py`, then run `/check-changes money`.
4. Open `.claude/instructions-loaded.log`. A hook writes one line there for each instruction file that loads, with the reason.

`/check-changes` uses `.claude/commands/`, which still works. The docs now recommend `.claude/skills/<name>/SKILL.md` for new commands, because a skill can also carry supporting files.

## Load test

[docs/load-test.md](docs/load-test.md) shows the order in which the files loaded.

Docs: [memory and rules](https://code.claude.com/docs/en/memory), [skills and commands](https://code.claude.com/docs/en/skills), [hooks](https://code.claude.com/docs/en/hooks)
