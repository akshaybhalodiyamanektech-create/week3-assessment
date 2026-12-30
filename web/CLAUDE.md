# Web folder (JavaScript)

These add to the root CLAUDE.md and apply only to work in `web/`.

- ES modules, no framework and no build step. Use named exports only.
- Formatting functions are pure: no DOM access and no network calls.
- Show money with `formatRupees(paise)`. Do not divide by 100 anywhere else.
- Show a status with `statusLabel(status)`, never the raw value.
