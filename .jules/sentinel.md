## 2026-05-19 - Bounding Simulation Parameters
**Vulnerability:** Resource exhaustion (DoS) via unbounded simulation parameters.
**Learning:** In simulations using NumPy/Pandas, large input values (like `days`) can lead to massive memory allocation and CPU usage, causing the process to hang or crash.
**Prevention:** Always validate and bound simulation-related inputs (e.g., `days` bounded to 3650) and ensure they are of the expected type.
