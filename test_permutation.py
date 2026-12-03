from sympy.combinatorics import Permutation, Cycle

def test_non_disjoint_cycles():
    p = Permutation(Cycle(0, 1)(0, 1))
    print("Permutation created successfully:")
    print(p)
    print("Array form:", p.array_form)
    print("Cyclic form:", p.cyclic_form)
    
    # Test if it's the identity permutation
    assert p.is_Identity, "The permutation should be the identity"

    # Test with a more complex non-disjoint cycle
    q = Permutation(Cycle(0, 1, 2)(1, 2, 3))
    print("\nMore complex permutation:")
    print(q)
    print("Array form:", q.array_form)
    print("Cyclic form:", q.cyclic_form)
    
    # The expected result should be [2,3,0,1]
    assert q.array_form == [2,3,0,1], "The permutation is not correct"

print("Running tests...")
test_non_disjoint_cycles()
print("All tests passed successfully.")
