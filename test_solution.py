import solution
import tempfile
import os


def test_aggregate_csv():
    content = 'A,B,C\n1,2,3\n4,5,6\n7,8,9'  
    with tempfile.NamedTemporaryFile(delete=False, mode='w', newline='') as tmp_file:
        tmp_file.write(content)
        tmp_file.flush()
        filename = tmp_file.name
    
    headers, sums, averages = solution.aggregate_csv(filename)
    
    assert headers == ['A', 'B', 'C']
    assert sums == [12.0, 15.0, 18.0]
    assert averages == [4.0, 5.0, 6.0]
    
    os.remove(filename)
    print('PASS')

test_aggregate_csv()