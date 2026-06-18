## 2026-06-18 - Centralized Input Validation for Mathematical Simulations
**Vulnerability:** Denial of Service (DoS) and numerical instability via unvalidated simulation parameters (days, mu, sigma).
**Learning:** Mathematical simulation parameters can be exploited to cause resource exhaustion (e.g., extremely large `days`) or numerical overflows (e.g., extreme `mu` or `sigma` in exponential functions).
**Prevention:** Implement strict type and range validation using a centralized helper. Always check for `bool` explicitly as it is a subclass of `int` in Python and can pass `isinstance(val, int)` checks.
