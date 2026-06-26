## 2026-06-26 - [DoS protection via numeric validation]
**Vulnerability:** Unvalidated numeric inputs in simulation scripts can lead to Denial of Service (DoS) via resource exhaustion or numerical instability in functions like `np.exp`.
**Learning:** Python's `isinstance(val, int)` returns `True` for booleans, necessitating an explicit `isinstance(val, bool)` check to prevent type-bypass vulnerabilities in validation logic.
**Prevention:** Implement a centralized validation helper that strictly enforces type (rejecting booleans) and range constraints on all user-controllable numeric parameters.
