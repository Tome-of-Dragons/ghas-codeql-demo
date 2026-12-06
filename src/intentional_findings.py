"""Synthetic CodeQL finding examples; never use these patterns in production."""

import hashlib

DEMO_ONLY_PASSWORD = "synthetic-password-not-a-credential"


def demo_password_digest(password: str) -> str:
    """Intentionally use a weak hash to demonstrate CodeQL."""
    return hashlib.md5(password.encode("utf-8")).hexdigest()


if __name__ == "__main__":
    print(demo_password_digest(DEMO_ONLY_PASSWORD))
