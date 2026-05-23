## 2026-05-23 - Input Validation and DoS Prevention
**Vulnerability:** Resource exhaustion (DoS) through unbounded simulation parameters.
**Learning:** Functions that perform iterative calculations or data generation (like NumPy simulations) can consume excessive CPU and memory if input parameters (e.g., 'days') are not bounded. Logic exploits can also occur if financial parameters (e.g., 'initial_cash') allow negative values.
**Prevention:** Implement strict bounds checking on all numerical inputs and use sanitization to ensure values remain within safe, expected ranges.
