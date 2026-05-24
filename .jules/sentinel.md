## 2026-05-24 - Resource Exhaustion via Unbounded Parameters
**Vulnerability:** Lack of input validation on simulation parameters (e.g., `days`) could lead to resource exhaustion (CPU/Memory) if extremely large values are provided.
**Learning:** Even internal simulation tools should have basic input validation to prevent accidental or intentional Denial of Service (DoS) within the environment.
**Prevention:** Always bound numerical inputs that control iteration counts or memory allocation to sensible maximums.
