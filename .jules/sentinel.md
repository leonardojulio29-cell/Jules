## 2026-05-17 - [Input Validation for Resource Exhaustion and Logic Exploits]
**Vulnerability:** Lack of input validation on simulation parameters (`days`) and financial parameters (`initial_cash`).
**Learning:** Simulations involving random data generation can be used for DoS if parameters like the number of days are not bounded, as they can lead to excessive memory and CPU consumption. Financial logic often assumes positive values, and negative inputs can lead to unexpected behavior or exploits.
**Prevention:** Always validate and bound user-controllable parameters that affect resource consumption or financial logic.
