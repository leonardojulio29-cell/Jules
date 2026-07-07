## 2026-07-06 - Input Validation for DoS Prevention
**Vulnerability:** Unvalidated numeric parameters in `simulate_bitcoin_prices` (specifically `days`) allowed for massive memory allocation ($10^9$ days $\approx$ 75GiB), leading to process termination (DoS).
**Learning:** Python's `isinstance(True, int)` is `True`, meaning standard type checks can be bypassed by booleans, which might cause unexpected behavior in numerical libraries like `numpy` if not explicitly handled.
**Prevention:** Implement a centralized `_validate_numeric` helper that explicitly rejects `bool` and enforces strict upper/lower bounds for all sensitive numeric inputs.
