## 2026-06-16 - Input Validation and DoS Mitigation
**Vulnerability:** Denial of Service (DoS) and numerical instability via unvalidated simulation parameters.
**Learning:** Unchecked numeric inputs, especially those used as loop counters (`days`) or in exponential functions (`mu`, `sigma`), can lead to resource exhaustion or `inf`/`nan` values, crashing the application or causing incorrect results.
**Prevention:** Implement strict type checking (including rejecting booleans where appropriate) and range validation for all user-controllable numeric inputs.
