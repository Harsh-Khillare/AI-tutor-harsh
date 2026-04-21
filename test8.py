def test_case_8():
# test8.py
# Test zip and enumerate

def test_case_8():
    a = ['a', 'b', 'c']
    b = [1, 2, 3]
    zipped = list(zip(a, b))
    assert zipped == [('a', 1), ('b', 2), ('c', 3)]
    enum = list(enumerate(a))
    assert enum == [(0, 'a'), (1, 'b'), (2, 'c')]
