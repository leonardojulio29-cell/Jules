## 2026-06-17 - Input Validation for Numerical Stability and DoS Prevention
**Vulnerability:** Unvalidated simulation parameters (days, mu, sigma) allowed for resource exhaustion and numerical overflows.
**Learning:** Mathematical functions like np.exp and large-range loops can be exploited for Denial of Service if inputs are not strictly bounded and type-checked (especially rejecting booleans).
**Prevention:** Use a centralized validation helper to enforce strict type checking and range boundaries on all user-controllable simulation inputs.
