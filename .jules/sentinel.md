## 2025-05-26 - Unbounded simulation parameters leading to DoS
**Vulnerability:** The `days` parameter in `simulate_bitcoin_prices` was not validated or capped, allowing for extremely large values (e.g., 10^9) that cause Out-of-Memory (OOM) errors and process crashes.
**Learning:** In numerical simulation environments (NumPy/Pandas), seemingly harmless integer inputs can lead to massive memory allocations if used to define array sizes.
**Prevention:** Always validate and enforce reasonable upper bounds on parameters that control resource allocation or iteration counts.
