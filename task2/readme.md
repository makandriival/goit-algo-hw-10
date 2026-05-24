## Task 2: Numerical Integration via Monte Carlo Method

### Comparison results (for $f(x) = x^2$ on the interval $[0, 2]$):
* **Exact value (`SciPy quad`)**: `2.666667`
* **Monte Carlo ($N=100$)**: High error due to the small number of random samples.
* **Monte Carlo ($N=10,000$)**: Result approaches the exact value; error decreases noticeably.
* **Monte Carlo ($N=1,000,000$)**: Result is very close to the `SciPy` value (accurate to 2–3 decimal places).

### Conclusions:
1. The Monte Carlo method demonstrated its **correctness and effectiveness**: as the number of random samples ($N$) increases, the accuracy of the integral estimate steadily improves, confirming the **Law of Large Numbers**.
2. **Why this method matters**: In practice, computing an integral analytically is often too difficult or impossible. Monte Carlo is a universal approach — its complexity and algorithm remain unchanged regardless of how complicated the integrand is. It is indispensable for computing multi-dimensional integrals in complex physical and financial models, where exact numerical methods (like `SciPy`) become too cumbersome.