import pytest
from validator import is_valid_password

@pytest.mark.parametrize("password, expected", [
    ("abcdefg1", True),        # valid, minimum length (8)
    ("a" * 19 + "1", True),    # valid, maximum length (20)
    ("abcdef1", False),        # boundary: 7 characters
    ("a" * 20 + "1", False),   # boundary: 21 characters
    ("abcdefgh", False),       # no digit
    ("", False),               # empty input
    (None, False),             # invalid type
    (12345678, False),         # number instead of string
])
def test_password(password, expected):
    assert is_valid_password(password) == expected