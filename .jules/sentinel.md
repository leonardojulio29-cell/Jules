## 2026-07-01 - Input Validation for DoS Prevention
**Vulnerability:** Unvalidated numeric parameters in simulation scripts can trigger Denial of Service (DoS) through resource exhaustion (e.g., massive `days` values) or numerical instability in exponential calculations.
**Learning:** Python's `isinstance(val, int)` returns `True` for booleans, which can bypass simple type checks. Explicitly rejecting `bool` using `isinstance(v, bool)` is necessary for robust numeric validation.
**Prevention:** Implement a centralized `_val` helper to enforce strict type (rejecting booleans) and range checks on all user-controlled numeric parameters. Always include a `.gitignore` and clean up `__pycache__` before PR submission.
