## 2026-06-04 - Input Validation and DoS Protection
**Vulnerability:** Lack of input validation in simulation functions allowed for potential Denial of Service (DoS) via resource exhaustion (extremely large `days` value) and logic errors (negative currency/price values).
**Learning:** Even simple numerical simulations can be abused to crash a system or produce invalid financial states if user-controllable parameters are not strictly bounded and typed.
**Prevention:** Implement rigorous type and range checks at the entry points of all simulation and trading functions. Use `TypeError` for invalid types and `ValueError` for out-of-bounds values.
