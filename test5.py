def test_case_5():
# test5.py
# Test file operations (mocked with StringIO)
from io import StringIO

def test_case_5():
    f = StringIO()
    f.write('test')
    f.seek(0)
    assert f.read() == 'test'
