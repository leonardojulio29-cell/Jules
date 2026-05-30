## 2026-05-30 - Resource Exhaustion in Simulations
**Vulnerability:** Unbounded 'days' parameter in Bitcoin price simulation allowed for potential Denial of Service (DoS) via memory and CPU exhaustion.
**Learning:** Simulations involving large-scale data generation (like NumPy-based GBM) can easily crash a process if inputs are not strictly bounded.
**Prevention:** Always implement hard limits on simulation parameters that control the size of DataFrames or the number of iterations in a loop.
