# utils/helpers.py
def validate_email(email):
    """Simple email validation example."""
    return "@" in email and "." in email
