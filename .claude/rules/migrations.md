---
paths:
  - "api/migrations/**/*.sql"
---

# Database migration rules

- Never edit a migration that is already committed. Add a new file with the next number, for example `002_add_refund.sql`.
- Money columns are `INTEGER` and end in `_paise`.
- Start each file with a comment that says what it does and how to undo it.
