## 2025-05-21 - Resource Exhaustion in Simulation Parameters
**Vulnerability:** The `simulate_bitcoin_prices` function accepted an unbounded `days` parameter, which could lead to Denial of Service (DoS) through memory and CPU exhaustion if a very large value was provided.
**Learning:** Simulation parameters that control the size of data structures (like NumPy arrays) must be validated and bounded to prevent resource exhaustion attacks.
**Prevention:** Implement strict input validation with reasonable upper bounds for all parameters that influence resource allocation.

## 2025-05-21 - Inclusion of Binary Artifacts in Patches
**Vulnerability:** Committing binary artifacts like `__pycache__` or `.pyc` files is a security risk as they are not human-readable and can potentially hide malicious code.
**Learning:** Automated tools or accidental staging can lead to binary files being included in the repository, bypassing human code review.
**Prevention:** Use a `.gitignore` file to exclude all temporary and compiled artifacts, and always verify the list of files to be committed.
