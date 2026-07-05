## 2026-07-05 - DoS and Numerical Instability Prevention
**Vulnerability:** Resource exhaustion (DoS) via unvalidated `days` parameter and numerical instability/overflow via `mu` and `sigma` in NumPy-based simulations.
**Learning:** Python's `isinstance(True, int)` behavior allows booleans to bypass simple integer type checks. Financial simulations using `np.exp` are particularly sensitive to large exponents, which can lead to overflows or hangs.
**Prevention:** Implement a centralized `_validate_numeric` helper that explicitly rejects booleans using `isinstance(val, bool)` and enforces strict range limits on all simulation parameters.
