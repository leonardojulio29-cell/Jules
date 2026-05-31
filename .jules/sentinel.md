# Sentinel Security Journal

## 2026-05-31 - Input Validation for DoS Protection
**Vulnerability:** Resource exhaustion (Denial of Service) via unbounded simulation parameters.
**Learning:** The `simulate_bitcoin_prices` function accepted an arbitrary number of `days`, which could lead to excessive memory and CPU consumption.
**Prevention:** Implement strict bounds and type checking for all user-controllable simulation parameters.

## 2026-05-31 - Committing Compiled Python Bytecode
**Vulnerability:** Binary artifacts in version control.
**Learning:** Committing `__pycache__` or `.pyc` files is a security risk as they cannot be easily reviewed for malicious logic and bloat the repo.
**Prevention:** Always use a `.gitignore` file and clean the environment before submission.
