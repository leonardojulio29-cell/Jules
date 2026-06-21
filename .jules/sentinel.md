## 2026-06-21 - Numerical Stability and DoS Prevention
**Vulnerability:** Unvalidated numeric inputs in simulation scripts can lead to Denial of Service (DoS) via memory/resource exhaustion (extremely large `days`) or numerical instability/overflows (extreme `mu`/`sigma` causing `inf`/`nan`).
**Learning:** Python's `isinstance(val, int)` returns `True` for `bool`, which can bypass logic that expects real integers. Strict type checks must explicitly reject `bool`.
**Prevention:** Implement centralized validation helpers like `_validate_numeric` that enforce strict type checking (rejecting `bool`) and reasonable range constraints before performing expensive or sensitive mathematical operations.
