## 2026-05-25 - Resource Exhaustion Protection in Simulations
**Vulnerability:** Unbounded simulation parameters (like `days`) could lead to Denial of Service (DoS) by exhausting CPU and memory resources when using NumPy and Pandas.
**Learning:** Simulations involving large-scale data generation must have strict upper bounds on parameters that govern the size of the generated data structures.
**Prevention:** Always implement input validation and bounding for parameters that control loop iterations or data structure allocation in simulation logic.
