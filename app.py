```python
import os
import hmac
import getpass

# Load the password from an environment variable (do not hard‑code secrets)
PASSWORD = os.getenv("APP_PASSWORD")
if PASSWORD is None:
    raise RuntimeError("Environment variable APP_PASSWORD is not set.")


def login(user_input: str) -> bool:
    """
    Verify the supplied password using a constant‑time comparison
    to mitigate timing attacks.

    Returns True if access is granted, otherwise False.
    """
    if hmac.compare_digest(user_input, PASSWORD):
        print("Access granted")
        return True
    else:
        print("Access denied")
        return False


if __name__ == "__main__":
    # Prompt securely without echoing the password
    entered_password = getpass.getpass("Enter password: ")
    login(entered_password)
```