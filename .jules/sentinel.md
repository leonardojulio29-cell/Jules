## 2026-06-19 - Centralized Numeric Validation for DoS Prevention
**Vulnerability:** Unvalidated numeric parameters (days, s0, mu, sigma) could lead to Denial of Service via resource exhaustion (e.g., extremely large 'days') or numerical instability in `np.exp` and `np.sqrt`.
**Learning:** Even simple simulation scripts need strict type and range validation. Booleans in Python are a subclass of integers, so `isinstance(val, int)` passes for `True/False`, which must be explicitly handled if not desired.
**Prevention:** Use a centralized helper like `_validate_numeric` to enforce strict type checking (rejecting bools) and range boundaries on all user-controllable inputs.
