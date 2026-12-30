---
description: Check uncommitted changes against this team's CLAUDE.md and rules, then run the matching tests
argument-hint: "[focus, e.g. money or tests]"
disable-model-invocation: true
allowed-tools: Bash(git status *) Bash(git diff *) Bash(python3 -m pytest *) Bash(node --test *)
---

Check my uncommitted changes before I commit them.

Extra focus from me (may be empty): $ARGUMENTS

## Changed files

!`git status --short`

## Diff

!`git diff HEAD`

## Steps

1. If nothing changed, say so and stop.
2. Read each changed file, including untracked ones, so that its folder CLAUDE.md and path rules load.
3. Compare the changes with those instructions. Do not edit any file.
4. Run the API tests if `api/` changed and the web tests if `web/` changed.
5. Report in this format:

| File:line | Rule broken | Fix |
| - | - | - |

Then one line with the test result, and a last line that is either `READY TO COMMIT` or `FIX FIRST`.
