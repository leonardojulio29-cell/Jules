## 2026-06-28 - Input Validation for DoS Prevention
**Vulnerability:** Unvalidated numeric inputs (`days`, `initial_cash`) could lead to Denial of Service via resource exhaustion or numerical instability in `np.exp`.
**Learning:** Python's `isinstance(val, int)` returns `True` for `bool`, requiring an explicit check (`isinstance(val, bool)`) to prevent type bypasses.
**Prevention:** Implement a centralized validation helper (`_val`) that enforces strict type checking (rejecting booleans) and range limits for all external simulation parameters.
