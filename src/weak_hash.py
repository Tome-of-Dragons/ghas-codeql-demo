"""Synthetic CodeQL finding; never use this password-hashing pattern."""

import hashlib

DEMO_ONLY_PASSWORD = "synthetic-password-not-a-credential"


def demo_password_digest(password: str) -> str:
    """Intentionally use a weak hash for the static-analysis demo."""
    return hashlib.md5(password.encode("utf-8")).hexdigest()


if __name__ == "__main__":
    demo_password_digest(DEMO_ONLY_PASSWORD)
    print("Synthetic GHAS demo completed.")
