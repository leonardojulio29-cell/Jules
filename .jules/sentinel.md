## 2026-06-01 - Input Validation for Simulation Parameters
**Vulnerability:** Resource exhaustion (DoS) via unbounded `days` parameter and potential logic errors with negative `initial_cash`.
**Learning:** Simulation functions that allocate memory or perform loops based on user-provided integers must be bounded to prevent crashing the service or exhausting resources.
**Prevention:** Always validate numeric inputs for type and range. Use `isinstance` for type checking and explicit range checks for bounds.
