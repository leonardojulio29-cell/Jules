## 2026-07-02 - Strict Numeric Validation for DoS Prevention
**Vulnerability:** Unvalidated numeric parameters in simulations can lead to Denial of Service (DoS) via resource exhaustion (e.g., massive memory allocation for long durations) or numerical instability (e.g., overflow in exponential functions).
**Learning:** Python's `isinstance(val, int)` returns `True` for boolean values because `bool` is a subclass of `int`. This can bypass naive numeric validation. A centralized validation helper must explicitly reject booleans using `isinstance(val, bool)` and enforce strict range limits.
**Prevention:** Always use a robust validation helper that checks both type (rejecting booleans) and range. Consolidate validation logic to ensure consistent enforcement across the codebase.
