from bank import value

def test_hello():
    assert value("hello") == 0

def test_h():
    assert value("hi") == 20

def test_no_greeting():
    assert value("Morning") == 100

def test_case_insensitivity():
    assert value("Hello") == 0 and value("hello") == 0
