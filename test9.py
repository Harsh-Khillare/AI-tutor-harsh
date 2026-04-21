def test_case_9():
# test9.py
# Complex test: Check for correct exception handling and list comprehensions

def test_case_9():
    # Test list comprehension with filtering and mapping
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    result = [x * 2 for x in data if x % 3 == 0]
    assert result == [6, 12, 18]

    # Test exception handling
    try:
        _ = 1 / 0
    except ZeroDivisionError as e:
        assert str(e) == 'division by zero'
    else:
        assert False, 'ZeroDivisionError not raised'
