## 2026-06-14 - DoS and Numerical Instability in Simulation Parameters
**Vulnerability:** `simulate_bitcoin_prices` was vulnerable to Denial of Service (DoS) via resource exhaustion if a very large number of `days` was requested. Additionally, unvalidated `mu` and `sigma` parameters could lead to numerical overflows or instability in the Geometric Brownian Motion calculation.
**Learning:** Even simple local simulation scripts can be crashed or made to consume excessive resources if user-controllable parameters are used in loops or mathematical functions like `np.exp` without strict bounds.
**Prevention:** Always implement strict type checking and range enforcement for mathematical simulation parameters to ensure stability and prevent resource exhaustion.
