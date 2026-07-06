## 2026-07-06 - Input Validation for DoS Prevention
**Vulnerability:** Resource Exhaustion (DoS) and Numerical Instability via unvalidated numeric inputs.
**Learning:** Extremely large values for 'days' in 'simulate_bitcoin_prices' could cause memory exhaustion during array allocation. Additionally, booleans in Python are subclasses of integers and can bypass simple 'isinstance(val, int)' checks, potentially leading to unintended behavior if 'True' (1) or 'False' (0) is passed where a larger range is expected.
**Prevention:** Implement a centralized '_validate_numeric' helper that explicitly rejects booleans using 'isinstance(val, bool)' and enforces strict upper/lower bounds on all simulation parameters.
