import sympy as sp

def test_point(method):
    try:
        result = method()
        print(f"Success: {result}")
    except Exception as e:
        print(f"Error: {type(e).__name__}: {str(e)}")

print("Testing with evaluate(False):")
test_point(lambda: sp.S('Point2D(Integer(1),Integer(2))', evaluate=False))

print("\nTesting with context manager:")
test_point(lambda: exec("d={}\nwith sp.evaluate(False): d['result'] = sp.S('Point2D(Integer(1),Integer(2))')", globals()) or globals()['d']['result'])

print("\nTesting without evaluate(False):")
test_point(lambda: sp.S('Point2D(Integer(1),Integer(2))'))

print("\nTesting with evaluate=False as argument:")
test_point(lambda: sp.S('Point2D(Integer(1),Integer(2))', evaluate=False))

print("\nScript completed.")
