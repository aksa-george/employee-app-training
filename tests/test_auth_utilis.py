import pytest
from auth.utilis import hash_password, verify_password


@pytest.fixture
def password():
    return hash_password("secret123")


def test_verify_password_accepts_correct_password(password):
    assert verify_password("secret123", password) is True


def test_verify_password_rejects_wrong_password(password):
    assert verify_password("wrong-pass", password) is False


def test_verify_password_rejects_empty_string():
    hashed = hash_password("secret123")
    assert verify_password("", hashed) is False
