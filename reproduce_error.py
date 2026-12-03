from sympy.physics.quantum.dagger import Dagger
from sympy.physics.quantum.operator import Operator
from sympy.physics.quantum import IdentityOperator

# Create an operator A
A = Operator('A')

# Create the identity operator
Identity = IdentityOperator()

# Test multiplication with A
print("A * Identity:", A * Identity)

# Create the daggered version of A
B = Dagger(A)

# Test multiplication with B
print("B * Identity:", B * Identity)
