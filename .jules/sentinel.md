## 2026-07-05 - DoS via Unvalidated Numeric Input
**Vulnerability:** Unvalidated numeric parameters (e.g., `days=10**9`) allowed resource exhaustion, leading to process termination (Killed).
**Learning:** Python booleans bypass `isinstance(val, int)` checks because `bool` is a subclass of `int`. Explicit `isinstance(val, bool)` checks are necessary for strict type validation.
**Prevention:** Implement a centralized `_validate_numeric` helper that enforces strict type checking (rejecting booleans) and range boundaries for all sensitive numeric inputs.
