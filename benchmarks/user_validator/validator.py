"""
User Validator Module for DevTrace AI Benchmarking.
Validates authentication credentials, usernames, and email formats with a regex bug.
"""

import re


def validate_username(username: str) -> bool:
    """
    Validates username format:
    - 3 to 20 characters long
    - Alphanumeric characters and underscores only
    """
    if not isinstance(username, str):
        return False
    pattern = r"^[a-zA-Z0-9_]{3,20}$"
    return bool(re.match(pattern, username))


def validate_password(password: str) -> bool:
    """
    Validates password complexity:
    - Minimum 8 characters
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one digit
    """
    if not isinstance(password, str) or len(password) < 8:
        return False

    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)

    return has_upper and has_lower and has_digit


def validate_email(email: str) -> bool:
    r"""
    Validates email syntax.

    BUG: Overly restrictive regex pattern that only allows 2 to 3 letter TLDs (like .com, .net),
    causing modern multi-part domains (.co.uk) or modern TLDs (.technology, .software, .online) to fail!
    """
    if not isinstance(email, str) or not email:
        return False

    # BUG: Only allows 2-3 character TLDs, failing valid emails like contact@devtrace.technology
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)+$"
    return bool(re.match(pattern, email))
