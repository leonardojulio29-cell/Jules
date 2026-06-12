## 2026-06-12 - Input Validation for DoS Prevention
**Vulnerability:** Unvalidated numeric inputs (`days`, `mu`, `sigma`) in simulation loops can lead to resource exhaustion (DoS) or numerical instability (Overflow/NaN).
**Learning:** Even local simulation scripts require strict input bounds to prevent excessive memory allocation or CPU cycles when processing large ranges in loops.
**Prevention:** Implement explicit type checking (`isinstance`) and range validation (`ValueError`) for all user-controllable numeric parameters before they enter computation loops or library functions like `np.exp`.
