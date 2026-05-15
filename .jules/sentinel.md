## 2024-05-15 - [Security] Input Validation for Simulation Parameters
**Vulnerability:** Potential resource exhaustion (DoS) via uncontrolled `days` parameter in price simulation.
**Learning:** Simulation parameters that drive resource-intensive operations (like large array allocations) must be bounded.
**Prevention:** Always implement range checks and sanity validation for numerical inputs in simulation logic.
