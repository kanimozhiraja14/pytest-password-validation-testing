def is_valid_password(password):
    return (
        isinstance(password, str)
        and 8 <= len(password) <= 20
        and any(c.isdigit() for c in password)
    )