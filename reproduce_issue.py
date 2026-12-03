from sympy.combinatorics import Permutation

try:
    p = Permutation([[0,1],[0,1]])
    print("Permutation created successfully:")
    print(p)
except ValueError as e:
    print("ValueError raised:", str(e))

print("Script completed successfully, no errors.")
