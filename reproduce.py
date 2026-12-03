from sympy.combinatorics.permutations import Permutation
from sympy.combinatorics import Cycle

class MyPermutation(Permutation):
    def __new__(cls, *args, **kwargs):
        obj = super().__new__(cls, *args, **kwargs)
        obj.extra = "MyPermutation instance"
        return obj

def test_instance_type(p, expected_type):
    assert isinstance(p, expected_type), f"Expected {expected_type}, got {type(p)}"
    print(f"✓ Type is {expected_type}")

def test_operations():
    print("\nTesting basic instantiation:")
    # Test different ways to create instances
    p1 = MyPermutation([0, 1, 2])  # Array form
    test_instance_type(p1, MyPermutation)
    
    p2 = MyPermutation(1, 2)  # Cyclic form
    test_instance_type(p2, MyPermutation)
    
    p3 = MyPermutation([[1, 2]])  # List of cycles
    test_instance_type(p3, MyPermutation)
    
    print("\nTesting operations:")
    # Test basic operations
    q = p1 * p2  # Multiplication
    test_instance_type(q, MyPermutation)
    
    r = ~p1  # Inversion
    test_instance_type(r, MyPermutation)
    
    s = p1**2  # Power
    test_instance_type(s, MyPermutation)
    
    print("\nTesting class methods:")
    # Test class methods
    t = MyPermutation.random(5)  # Random permutation
    test_instance_type(t, MyPermutation)
    
    u = MyPermutation.unrank_lex(3, 2)  # Unrank
    test_instance_type(u, MyPermutation)
    
    print("\nTesting cycle conversion:")
    # Test cycle conversion
    c = Cycle(1, 2)
    v = MyPermutation(c)
    test_instance_type(v, MyPermutation)
    
    print("\nTesting empty/identity permutation:")
    # Test empty permutation
    w = MyPermutation()
    test_instance_type(w, MyPermutation)
    
    print("\nAll tests passed!")

test_operations()