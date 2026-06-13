## 2026-06-13 - DoS via Numerical Simulation Parameters
**Vulnerability:** Simulation inputs like `days`, drift (`mu`), and volatility (`sigma`) were unvalidated, allowing for potential Denial of Service (DoS) via resource exhaustion or numerical instability (e.g., overflows in `np.exp`).
**Learning:** Even simple local simulation scripts can be crashed or made to consume excessive resources if user-controllable parameters are used directly in loop ranges or mathematical functions without bounds.
**Prevention:** Implement strict type checking and range enforcement for all numerical simulation inputs. Set a hard upper limit for resource-intensive parameters like the number of simulation days.
