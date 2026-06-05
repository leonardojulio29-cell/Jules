## 2026-06-05 - DoS Prevention via Input Validation
**Vulnerability:** Denial of Service (DoS) through resource exhaustion by providing large integer values for simulation parameters (e.g., `days`).
**Learning:** Simulation loops and memory allocation (like `np.random.normal(0, 1, days)`) can be exploited to crash an application if the input is not strictly bounded.
**Prevention:** Always implement strict upper bounds for any user-controllable input that dictates loop iterations or memory allocation.
