## 2025-05-15 - DoS via Unbounded Simulation Parameters
**Vulnerability:** Resource exhaustion (Denial of Service) via the `days` parameter in NumPy-based simulations.
**Learning:** Simulation parameters that control the size of arrays or the number of iterations can be exploited to consume excessive CPU and memory if not bounded.
**Prevention:** Always validate and enforce reasonable upper bounds on parameters that directly affect resource allocation.
