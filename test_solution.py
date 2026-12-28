import solution

def test_aggregate_sales():
    # Create a mock CSV string
    data = """
    Category,Amount
    A,100
    A,200
    B,150
    B,300
    C,120
    """
    # Write to a temporary CSV file
    with open('test_sales.csv', 'w') as f:
        f.write(data)
    
    expected = {'A': 300.0, 'B': 450.0, 'C': 120.0}
    result = solution.aggregate_sales('test_sales.csv')
    assert result == expected, f'Expected {expected}, but got {result}'

if __name__ == '__main__':
    test_aggregate_sales()
    print('PASS')