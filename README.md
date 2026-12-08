# GHAS CodeQL Demo

This is a clearly labeled, synthetic code-scanning demo. `src/weak_hash.py`
uses SHA-256 on non-sensitive sample data, demonstrating the safe alternative
to weak password hashing. `src/intentional_findings.py` is an isolated,
intentionally unsafe fixture that demonstrates CodeQL findings for weak
password hashing and clear-text logging.

The fixture's password-like string is synthetic and is not a credential. This
repository has no authentication service. Do not copy the finding fixture into
production code. For real password storage, use a dedicated password hash such
as Argon2, scrypt, or bcrypt rather than a fast general-purpose hash. CodeQL
default setup for Python is enabled; no separate CodeQL workflow is included.

Run the harmless example with:

```sh
python src/weak_hash.py
```

The intentionally unsafe fixture can also be run to demonstrate the finding:

```sh
python src/intentional_findings.py
```

`src/pr_finding_demo.py` is an additional synthetic weak-hashing example used
to demonstrate a new CodeQL alert in the pull request that adds it. It is not
a real credential or authentication flow.
