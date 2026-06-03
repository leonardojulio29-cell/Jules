## 2026-06-03 - Input Validation and DoS Protection
**Vulnerability:** Lack of input validation in `simulate_bitcoin_prices` and `simulate_trading` could lead to unexpected behavior, memory exhaustion (DoS), or logic errors (e.g., negative cash).
**Learning:** Even simple simulation scripts can be vulnerable to resource exhaustion if user-controllable parameters like the number of simulation days are not bounded.
**Prevention:** Always implement strict type checking and range validation for all public function arguments, especially those used in loop ranges or memory allocation.
