## 2026-05-16 - Input Validation and Resource Exhaustion Prevention
**Vulnerability:** Simulation parameters (like 'days') were not validated or bounded, potentially leading to Denial of Service (DoS) via resource exhaustion (memory/CPU) if extremely large values were provided. Financial inputs (like 'initial_cash') were also not checked for non-negativity, which could lead to logic exploits in trading simulations.
**Learning:** Even simple simulation scripts can be vulnerable to DoS if they lack bounds on iterative operations or resource-intensive calculations.
**Prevention:** Always validate and bound user-provided parameters that control loop iterations or memory allocation. Ensure financial parameters follow domain-specific constraints (e.g., non-negativity).
