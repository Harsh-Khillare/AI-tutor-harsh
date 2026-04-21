def test_case_2():
# test2.py
# Test dictionary operations and exception handling

def test_case_2():
    d = {'a': 1, 'b': 2}
    assert d.get('a') == 1
    assert d.get('c') is None
    try:
        _ = d['c']
    except KeyError:
        pass
    else:
        assert False, 'KeyError not raised'
