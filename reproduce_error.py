from sympy import Poly, symbols, S

x = symbols('x')

# Test cases from the PR description
print("Poly(x)*x:", Poly(x)*x)
print("x*Poly(x):", x*Poly(x))
print("-2*Poly(x):", -2*Poly(x))
print("S(-2)*Poly(x):", S(-2)*Poly(x))
print("Poly(x)*S(-2):", Poly(x)*S(-2))
