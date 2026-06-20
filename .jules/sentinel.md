## 2026-06-20 - Centralized Input Validation for Simulation Parameters
**Vulnerability:** Denial of Service (DoS) and Numerical Instability via unvalidated numeric inputs (days, mu, sigma, s0).
**Learning:** Even simple simulation scripts can be exploited to consume excessive CPU/Memory or crash with NaN/Overflows if parameters like `days` or `sigma` are not strictly bounded. Python's `isinstance(val, int)` returns `True` for `bool`, which can lead to unexpected behavior if not explicitly checked.
**Prevention:** Implement a centralized `_validate_numeric` helper that enforces both type (rejecting booleans) and range, and apply it to all user-controllable input entry points.
