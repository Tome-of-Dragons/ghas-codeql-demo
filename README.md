# GHAS CodeQL Demo

This is a clearly labeled, synthetic code-scanning demo. `src/weak_hash.py`
intentionally hashes a fake password-like value with MD5 so CodeQL can
demonstrate the `py/weak-sensitive-data-hashing` alert.

The value is not a credential, and this repository has no authentication
service. Do not copy the example into security-sensitive code. Enable CodeQL
default setup for Python in the repository's security settings; no separate
CodeQL workflow is included.

Run the harmless example with:

```sh
python src/weak_hash.py
```
