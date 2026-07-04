## 2026-07-04 - Denial of Service Prevention via Numeric Validation
**Vulnerability:** Unvalidated numeric parameters (`days`, `mu`, `sigma`) in simulation scripts could lead to resource exhaustion (DoS) or numerical instability in `np.exp`.
**Learning:** Python's `isinstance(True, int)` returns `True`, necessitating an explicit `isinstance(val, bool)` check in validation helpers to prevent booleans from bypassing type constraints.
**Prevention:** Implement a centralized validation helper that strictly enforces types (rejecting `bool`) and defines safe ranges for all simulation parameters.
