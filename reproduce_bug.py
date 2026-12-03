from sympy import MatrixSymbol, lambdify

x = MatrixSymbol('x', 2, 1)
expr = 1.0
f = lambdify(x, expr)

try:
    result = f([[1.0], [2.0]])
    print(f"Result: {result}")
except TypeError as e:
    print(f"TypeError occurred: {str(e)}")

print("Script completed.")
