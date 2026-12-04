"""Synthetic CodeQL demo using a modern hash for non-sensitive sample data."""

import hashlib

DEMO_MESSAGE = b"GHAS demo only"


def demo_digest(message: bytes) -> str:
    """Return a SHA-256 digest for non-sensitive demonstration data."""
    return hashlib.sha256(message).hexdigest()


if __name__ == "__main__":
    demo_digest(DEMO_MESSAGE)
    print("Synthetic GHAS demo completed.")
