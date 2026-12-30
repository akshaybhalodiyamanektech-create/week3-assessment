# API folder (Python)

These add to the root CLAUDE.md and apply only to work in `api/`.

- Python 3.10+, standard library only. Type hints on every public function.
- Business rules live in `orders.py`. Raise `OrderError(code, message)` for a rule failure, never a bare `ValueError`.
- `code` is UPPER_SNAKE_CASE, for example `ORDER_NOT_FOUND`. The message says how to fix the problem.
- Functions return a new order dict. Do not change the dict that was passed in.
