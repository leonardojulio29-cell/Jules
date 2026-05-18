## 2026-05-18 - Input Validation for Simulation Parameters
**Vulnerability:** Resource exhaustion (DoS) via large `days` parameter and logic exploit via negative `initial_cash`.
**Learning:** Simulation parameters that control loop iterations or financial math must be bounded and validated to prevent unintended resource consumption or logic bypasses.
**Prevention:** Always implement range checks for parameters that influence the scale of computation or represent real-world constraints (like non-negative currency).
