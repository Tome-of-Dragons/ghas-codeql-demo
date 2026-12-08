"""Synthetic CodeQL finding used to demonstrate alerts on a pull request."""

import hashlib


def intentionally_weak_demo_hash() -> str:
    """Hash only a synthetic password-like value for the CodeQL demo."""
    synthetic_password = "pr-demo-not-a-real-credential"
    password_bytes = synthetic_password.encode("utf-8")
    salt = b"pr-demo-static-salt"
    return hashlib.pbkdf2_hmac("sha256", password_bytes, salt, 310000).hex()


if __name__ == "__main__":
    print(intentionally_weak_demo_hash())
