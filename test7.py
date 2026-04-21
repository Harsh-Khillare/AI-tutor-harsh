def test_case_7():
# test7.py
# Test lambda functions with map and filter

def test_case_7():
    nums = [1, 2, 3, 4, 5]
    squares = list(map(lambda x: x * x, nums))
    evens = list(filter(lambda x: x % 2 == 0, nums))
    assert squares == [1, 4, 9, 16, 25]
    assert evens == [2, 4]
