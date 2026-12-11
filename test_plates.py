from plates import is_valid


def test_valid_plates():
    assert is_valid("CS50") is True
    assert is_valid("ECTO88") is True
    assert is_valid("NRVOUS") is True
    assert is_valid("AB") is True
    assert is_valid("HELLO") is True
    assert is_valid("AB1") is True
    assert is_valid("AAA222") is True


def test_length():
    # Too short
    assert is_valid("") is False
    assert is_valid("A") is False
    assert is_valid("5") is False
    # Too long
    assert is_valid("CS50P2X") is False
    assert is_valid("ABCDEFG") is False


def test_first_two_must_be_letters():
    assert is_valid("50CS") is False
    assert is_valid("C5") is False
    assert is_valid("5C") is False
    assert is_valid("1234") is False
    assert is_valid("A1B") is False


def test_numbers_only_at_end():
    assert is_valid("AAA22A") is False
    assert is_valid("CS5O") is False
    assert is_valid("AB1C2") is False


def test_first_number_cannot_be_zero():
    assert is_valid("CS05") is False
    assert is_valid("AB0") is False
    assert is_valid("ABC012") is False
    # Zeros are fine after a nonzero digit
    assert is_valid("CS50") is True
    assert is_valid("AB100") is True


def test_punctuation_and_spaces():
    assert is_valid("PI3.14") is False
    assert is_valid("CS 50") is False
    assert is_valid("AB-12") is False
    assert is_valid("HI!") is False
    assert is_valid("AB_12") is False


def test_returns_bool():
    assert isinstance(is_valid("CS50"), bool)
    assert isinstance(is_valid("50CS"), bool)
