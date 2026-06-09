## 2026-06-09 - Simulation Parameter Validation
**Vulnerability:** Numerical simulations often trust user-provided parameters like iteration counts or statistical inputs (drift, volatility), which can lead to Denial of Service (DoS) through resource exhaustion or numerical instability (e.g., overflows in exponential functions).
**Learning:** Even internal utility functions should practice defense-in-depth by validating inputs at the boundary. In Python, raising `TypeError` for types and `ValueError` for bounds is the idiomatic way to fail securely without leaking internal state.
**Prevention:** Implement strict upper bounds on loop ranges (e.g., `days` limit) and range checks on mathematical inputs that affect exponential growth or divisions.
