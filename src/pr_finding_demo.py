"""Synthetic CodeQL finding used to demonstrate alerts on a pull request."""

import hashlib


def intentionally_weak_demo_hash() -> str:
    """Hash only a synthetic password-like value for the CodeQL demo."""
    synthetic_password = "pr-demo-not-a-real-credential"
    return hashlib.md5(synthetic_password.encode("utf-8")).hexdigest()


if __name__ == "__main__":
    print(intentionally_weak_demo_hash())
