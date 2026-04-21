def test_case_3():
# test3.py
# Test set operations

def test_case_3():
    set1 = {1, 2, 3, 4}
    set2 = {3, 4, 5, 6}
    assert set1 & set2 == {3, 4}
    assert set1 | set2 == {1, 2, 3, 4, 5, 6}
    assert set1 - set2 == {1, 2}
