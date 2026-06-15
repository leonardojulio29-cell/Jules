## 2026-06-15 - Input Validation to Prevent DoS and Numerical Instability
**Vulnerability:** Denial of Service (DoS) through resource exhaustion and numerical instability in simulation parameters.
**Learning:** Even simple local simulation scripts can be crashed or made to consume excessive resources if user-controllable parameters (days, mu, sigma) are used in loops or mathematical functions without strict type checking and range enforcement.
**Prevention:** Implement strict type validation and upper bounds for parameters that control resource allocation (like loop iterations or array sizes) and range checks for numerical inputs to prevent mathematical errors like overflows.
