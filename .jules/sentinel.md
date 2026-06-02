## 2026-06-02 - Compiled Artifact Security
**Vulnerability:** Binary artifacts in source control.
**Learning:** Committing `__pycache__` or `.pyc` files creates security risks and repository pollution.
**Prevention:** Always maintain a `.gitignore` and purge bytecode before final submission.
