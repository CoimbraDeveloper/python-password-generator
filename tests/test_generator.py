import pytest
from src.generator import generate_password


def test_invalid_parameters():
    """Should throw an error if no character is selected."""
    with pytest.raises(ValueError):
        generate_password(length=10, use_digits=False, use_specials=False, use_lower=False, use_upper=False)

def test_password_length():
    """The password must contain a specific number of characters"""
    password = generate_password(length=30)
    assert len(password) == 30

def test_password_contains_digits():
    """Password must contain numeric characters"""
    password = generate_password(length=50, use_digits=True, use_specials=False)
    assert any(char.isdigit() for char in password)

def test_exclude_chars_digits():
    """The Password must not contain prohibited digits"""
    password = generate_password(length=100, use_digits=True, exclude_chars="0123456789")
    assert all(not char.isdigit() for char in password)

def test_password_contains_specials():
    """The password must not contain specific prohibited special characters"""    
    password = generate_password(length=50, use_digits=False, use_lower=True)
    specials = "!@#$%^&*()-_=+[]{};:,.<>?"
    assert any(char in specials for char in password)

def test_exclude_specific_chars():
    """The password must not contain specific prohibited characters"""
    forbidden = "ABCXYZ"
    password = generate_password(length=100, use_upper=True, use_lower=False, exclude_chars=forbidden)
    for char in forbidden:
        assert char not in password

def test_exclude_all_chars():
    """Should throw an error if all characters are forbidden"""
    forbidden = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    with pytest.raises(ValueError):
        generate_password(length=8, use_digits=False, use_specials=False, use_lower=False, use_upper=True, exclude_chars=forbidden)
