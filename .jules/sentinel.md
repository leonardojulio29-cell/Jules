## 2024-05-24 - DoS Risk in Simulation Parameters
**Vulnerability:** Unvalidated numeric inputs in simulation scripts can lead to Denial of Service via resource exhaustion or numerical instability in library functions like `np.exp`.
**Learning:** Python's `isinstance(val, int)` returns `True` for `bool`, allowing boolean inputs to bypass simple numeric checks. Centralizing validation ensures consistent defense.
**Prevention:** Implement a robust validation helper that explicitly rejects `bool` and enforces strict range limits for all user-controllable simulation parameters.
