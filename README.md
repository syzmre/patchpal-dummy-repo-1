# Simple Math Repo

A toy Python repo with intentional bugs for testing PatchPal.

## Bugs
1. `divide(a, b)` should raise ZeroDivisionError if `b == 0`, but currently returns 0.
2. `multiply(a, b)` incorrectly adds instead of multiplying.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```