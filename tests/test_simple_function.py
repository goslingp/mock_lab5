import pytest


from simple_function import simple_function


def test_simple_function1(monkeypatch):
    inputs = iter(["Peter", "Soccer"])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    outputs = []
    monkeypatch.setattr('builtins.print', lambda x: outputs.append(x))
    
    simple_function()
    assert outputs == ["Hello, Peter! Your favorite sport is Soccer."]

