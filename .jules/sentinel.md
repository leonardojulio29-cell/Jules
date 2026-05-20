# Sentinel Security Journal

## 2026-05-20 - Input Validation for Simulation Parameters
**Vulnerability:** Resource exhaustion (DoS) via unbounded `days` parameter and logic exploit via negative `initial_cash`.
**Learning:** Simulation parameters in NumPy/Pandas environments can lead to massive memory allocation if not bounded, and financial logic can be subverted with unexpected negative values.
**Prevention:** Implement strict bounds checking and validation for all user-provided simulation parameters.

## 2026-05-20 - Committing Binary Artifacts
**Vulnerability:** Committing binary artifacts or compiled files (e.g., `__pycache__`, `.pyc`) is considered a security risk because they cannot be human-reviewed and could potentially hide malicious logic.
**Learning:** Build artifacts and environment-specific caches should always be excluded from version control to maintain a clean and reviewable source-only history.
**Prevention:** Always use a `.gitignore` file and verify the staged changes to ensure only human-readable source code is committed.
