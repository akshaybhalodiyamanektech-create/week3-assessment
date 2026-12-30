---
paths:
  - "**/tests/**/*.py"
  - "**/*.test.js"
---

# Test rules

- One behaviour per test. The name says the behaviour, for example `test_cancel_rejects_shipped_order`.
- Every new error code needs a test that checks the `code`, not only that something was raised.
- Do not weaken or delete an assertion to make a test pass. Fix the code or ask.
