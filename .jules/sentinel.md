## 2026-06-06 - Denial of Service (DoS) via Resource Exhaustion
**Vulnerability:** Simulation functions accepted arbitrary integers for the number of simulation days, which were used to allocate memory and perform loops.
**Learning:** Even simple simulation scripts are vulnerable to DoS if user-controllable parameters are used in memory allocation (e.g., `np.random.normal(0, 1, days)`) without strict upper bounds.
**Prevention:** Always implement strict input validation and upper bounds (e.g., 100,000 days) for parameters that control resource consumption.
