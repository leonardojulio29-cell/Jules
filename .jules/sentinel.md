## 2026-06-07 - Denial of Service Protection and Input Validation
**Vulnerability:** Lack of input validation on simulation parameters (e.g., `days`) could lead to resource exhaustion (DoS) if an excessively large value is provided.
**Learning:** Even simple simulation scripts are vulnerable to Denial of Service (DoS) via resource exhaustion if user-controllable parameters are used in loop ranges or memory allocation without strict upper bounds.
**Prevention:** Implement strict upper bounds on resource-intensive parameters and validate all inputs for correct type and range.
