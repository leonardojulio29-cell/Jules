## 2024-05-24 - DoS and Numerical Instability via Unvalidated Parameters
**Vulnerability:** Unvalidated numeric inputs (days, s0, mu, sigma) could cause Denial of Service (resource exhaustion) or numerical instability (Overflow/NaN).
**Learning:** Python's 'isinstance(val, int)' returns True for booleans, which can bypass simple type checks. Explicitly rejecting bool or checking 'type(val)' is necessary for strict numeric validation.
**Prevention:** Implement a centralized validation helper like '_validate_numeric' that enforces both type (rejecting bool) and safe ranges for all user-controllable parameters.
