## 2026-06-25 - [Input Validation and DoS Prevention]
**Vulnerability:** Unvalidated numeric inputs (`days`, `mu`, `sigma`, `initial_cash`) in simulation functions could lead to Denial of Service (DoS) through resource exhaustion or numerical instability (NaN/Overflows) in `np.exp`.
**Learning:** Python's `isinstance(val, int)` returns `True` for booleans, which can bypass simple type checks. Robust numeric validation must explicitly reject `bool` and enforce reasonable bounds (e.g., `days <= 100,000`).
**Prevention:** Use a centralized `_validate_numeric` helper that strictly checks types (rejecting `bool`) and ranges before performing resource-intensive or mathematically sensitive operations.
