## 2026-05-22 - Resource Exhaustion Protection
**Vulnerability:** Resource exhaustion (DoS) via unbounded simulation parameters.
**Learning:** Simulation parameters that control loop iterations or memory allocation (like 'days' in NumPy/Pandas) can be exploited to cause DoS.
**Prevention:** Always validate and bound user-provided parameters that control simulation scale.
