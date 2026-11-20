"""
Test suite for User Validator module.
3 tests pass, 1 test fails due to the restrictive TLD regex in validate_email.
"""

from benchmarks.user_validator.validator import (
    validate_username,
    validate_password,
    validate_email,
)


def test_valid_username():
    assert validate_username("archita_26") is True
    assert validate_username("dev_user") is True
    assert validate_username("ab") is False  # Too short


def test_valid_password():
    assert validate_password("SecurePass123") is True
    assert validate_password("weak") is False  # Too short and missing components


def test_standard_email_passes():
    assert validate_email("user@gmail.com") is True
    assert validate_email("invalid-email-format") is False


def test_modern_tld_and_subdomain_emails():
    # Valid emails with modern domains (.technology, .software) or subdomains (.co.uk)
    # Because the regex pattern only allows 2-3 characters (like .com), this test fails!
    assert validate_email("contact@devtrace.technology") is True
