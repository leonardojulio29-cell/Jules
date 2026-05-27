## 2026-05-27 - Input Validation for Resource Protection
**Vulnerability:** Resource exhaustion (DoS) due to unbounded 'days' parameter in NumPy/Pandas simulation.
**Learning:** Simulations involving large arrays or dataframes can lead to memory exhaustion if parameters are not bounded.
**Prevention:** Always validate and bound user-controlled parameters that affect resource allocation (memory/CPU).
