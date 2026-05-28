## 2026-05-28 - Input Validation and DoS Prevention
**Vulnerability:** Unbounded 'days' parameter in NumPy/Pandas simulation and missing non-negative check for financial input 'initial_cash'.
**Learning:** Simulation parameters that control loop iterations or data structure sizes must be bounded to prevent resource exhaustion (DoS). Financial logic must validate non-negative values to prevent unintended behavior or exploits in simulations.
**Prevention:** Always implement strict type and range checks for user-supplied simulation parameters. Use 'isinstance' for type validation and explicit bounds for numerical inputs.
