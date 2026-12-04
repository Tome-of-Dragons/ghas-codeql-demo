# GHAS CodeQL Demo

This is a clearly labeled, synthetic code-scanning demo. `src/weak_hash.py`
uses SHA-256 on non-sensitive sample data, demonstrating the safe alternative
to weak password hashing.

The sample is not a credential, and this repository has no authentication
service. For password storage in real applications, use a dedicated password
hash such as Argon2, scrypt, or bcrypt rather than a fast general-purpose hash.
CodeQL default setup for Python is enabled; no separate CodeQL workflow is
included.

Run the harmless example with:

```sh
python src/weak_hash.py
```
