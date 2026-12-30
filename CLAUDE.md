# Order Desk

Small order system used by the whole team. `api/` is the Python order logic, `web/` is the JavaScript display code.

<!-- Maintainers: keep this file under 200 lines. Folder-only rules go in api/CLAUDE.md or web/CLAUDE.md, file-type rules go in .claude/rules/. -->

## Commands

- API tests: `python3 -m pytest api -q`
- Web tests: `node --test web/tests/*.test.js`
- Run the tests of the folder you changed before saying the work is done.

## Rules for every folder

- Store and pass money as integer paise (`total_paise`). Convert to rupees only for display, in `web/`.
- Order ids look like `ORD-1001`. Do not invent another format.
- Order status is one of `placed`, `shipped`, `delivered`, `cancelled`.
- Do not add a dependency without asking first.

## Git

- Branch names: `feature/<short-name>` or `fix/<short-name>`.
- Commit subject: imperative, under 60 characters, for example `Add refund status`.
