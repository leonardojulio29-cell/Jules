## 2026-06-10 - DoS Prevention via Input Validation
**Vulnerability:** Denial of Service (DoS) through resource exhaustion in simulation parameters.
**Learning:** Simulation loops using user-provided 'days' without upper bounds can lead to excessive memory allocation (NumPy arrays) and CPU usage.
**Prevention:** Always implement strict type checking and range enforcement (e.g., max 100,000 days) for loop-controlling parameters.
