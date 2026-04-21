def test_case_4():
# test4.py
# Test class and method usage

class Greeter:
    def __init__(self, name):
        self.name = name
    def greet(self):
        return f"Hello, {self.name}!"

def test_case_4():
    g = Greeter('World')
    assert g.greet() == 'Hello, World!'
