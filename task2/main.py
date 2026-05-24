import random
import scipy.integrate as integrate

# 1. Function to integrate: f(x) = x^2
def f(x):
    return x**2

# 2. Monte Carlo method
def integrate_monte_carlo(N):
    inside_points = 0
    for _ in range(N):
        x = random.uniform(0, 2)
        y = random.uniform(0, 4)
        if y <= f(x):
            inside_points += 1
            
    rectangle_area = 2 * 4  # Width 2 * Height 4
    return rectangle_area * (inside_points / N)

# 3. Exact calculation via SciPy
scipy_result, error = integrate.quad(f, 0, 2)

# Виведемо результати для різних N
print(f"Exact value (SciPy): {scipy_result:.6f}")
print("-" * 40)
for N in [100, 10000, 1000000]:
    mc_result = integrate_monte_carlo(N)
    diff = abs(scipy_result - mc_result)
    print(f"Monte Carlo (N={N:7,}): {mc_result:.6f} | Error: {diff:.6f}")
