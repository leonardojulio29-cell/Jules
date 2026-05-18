## 2024-05-14 - [Input Validation for Simulation]
**Vulnerability:** Denial of Service (DoS) and potential logic exploits.
**Learning:** Simulation parameters like `days` can be abused to cause memory exhaustion if not bounded. Negative `initial_cash` could lead to undefined behavior in trading logic.
**Prevention:** Always validate numeric inputs for reasonable bounds and expected types (e.g., positive integers for counts).
