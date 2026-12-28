import solution

def test_aggregate_sales():
    # Assuming 'sales.csv' contains:
    # Product,Sales
    # A,100
    # B,200
    # A,150
    result = solution.aggregate_sales('sales.csv')
    expected = {'A': 250.0, 'B': 200.0}
    assert result == expected, f'Expected {expected}, but got {result}'


test_aggregate_sales()
print('PASS')