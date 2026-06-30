## 2026-06-30 - DoS Prevention via Input Validation
**Vulnerability:** Unvalidated numeric parameters in simulation scripts (days, mu, sigma) could lead to resource exhaustion (DoS) or numerical instability in `np.exp`.
**Learning:** Python's `isinstance(val, int)` returns `True` for booleans, which can bypass numeric range validation. Explicit rejection of `bool` is required for robust security.
**Prevention:** Use a centralized validation helper that strictly checks types (rejecting `bool`) and enforces safe ranges before processing resource-intensive operations.
