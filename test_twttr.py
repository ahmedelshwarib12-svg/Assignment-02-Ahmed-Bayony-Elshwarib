from twttr import shorten


def test_lowercase():
    assert shorten("twitter") == "twttr"


def test_uppercase():
    assert shorten("TWITTER") == "TWTTR"


def test_mixed_case():
    assert shorten("CS50 Is Fun") == "CS50 s Fn"


def test_all_vowels():
    assert shorten("aeiouAEIOU") == ""


def test_no_vowels():
    assert shorten("rhythm") == "rhythm"


def test_numbers():
    assert shorten("CS50") == "CS50"


def test_punctuation_and_spaces():
    assert shorten("What's your name?") == "Wht's yr nm?"


def test_empty_string():
    assert shorten("") == ""


def test_returns_string():
    assert isinstance(shorten("hello"), str)
