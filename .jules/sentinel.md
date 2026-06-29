## 2026-06-29 - Numeric Input Validation and DoS Protection
**Vulnerability:** Lack of input validation on simulation parameters (`days`, `mu`, `sigma`, `initial_cash`) could lead to resource exhaustion (DoS) or numerical instability (Overflow).
**Learning:** Python's `isinstance(val, int)` returns `True` for booleans, which can bypass simple type checks. Explicitly rejecting `bool` using `isinstance(val, bool)` is necessary for robust numeric validation.
**Prevention:** Implement a centralized `_val` helper to enforce strict type (no bool), range, and value checks on all user-controlled numeric inputs.
