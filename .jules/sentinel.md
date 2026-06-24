## 2026-06-24 - DoS and Numerical Instability via Unvalidated Simulation Parameters
**Vulnerability:** Unvalidated numeric inputs in simulation scripts (days, mu, sigma) can lead to Denial of Service via resource exhaustion or numerical instability (NaN/Overflows) in mathematical functions like `np.exp`.
**Learning:** Python's `isinstance(True, int)` is `True`, so numeric validation must explicitly reject booleans. Centralizing validation in a helper like `_val` ensures consistent enforcement of types and ranges across the codebase.
**Prevention:** Implement strict type and range validation for all user-controllable parameters, especially those used in loops or exponential functions. Always include `if isinstance(val, bool): raise TypeError` when validating integers or floats.
