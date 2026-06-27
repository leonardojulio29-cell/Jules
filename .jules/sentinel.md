## 2025-06-25 - Prevent DoS via Input Validation
**Vulnerability:** Unvalidated numeric inputs (days, mu, sigma) in simulation scripts.
**Learning:** Python's `isinstance(True, int)` is `True`, allowing booleans to bypass type checks. Unbounded numeric inputs in loops or `np.exp` can lead to resource exhaustion (DoS) or numerical instability.
**Prevention:** Use a centralized helper like `_val` to strictly validate types (explicitly rejecting `bool`) and enforce safe ranges for all user-controllable parameters.
