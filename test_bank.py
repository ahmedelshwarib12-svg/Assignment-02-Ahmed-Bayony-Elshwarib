from bank import value


def test_hello():
    assert value("hello") == 0
    assert value("hello, Newman") == 0
    assert value("hello there, how are you?") == 0


def test_h_not_hello():
    assert value("hey") == 20
    assert value("hi") == 20
    assert value("How you doing?") == 20
    assert value("h") == 20
    assert value("help") == 20


def test_other():
    assert value("What's happening?") == 100
    assert value("Good morning") == 100
    assert value("yo hello") == 100
    assert value("") == 100
    assert value("123") == 100


def test_case_insensitive():
    assert value("HELLO") == 0
    assert value("Hello") == 0
    assert value("hElLo") == 0
    assert value("HEY") == 20
    assert value("H") == 20
    assert value("WHAT'S UP") == 100


def test_returns_int():
    assert isinstance(value("hello"), int)
    assert isinstance(value("hi"), int)
    assert isinstance(value("yo"), int)
