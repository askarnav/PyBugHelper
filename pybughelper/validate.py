import re

class PyBug(Exception):
    pass

class DataValidator:
    @staticmethod
    def is_valid_email(email):
        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        return bool(re.match(pattern, email))

    @staticmethod
    def is_strong_password(password):
        if len(password) < 8:
            return False
        if not any(c.isupper() for c in password):
            return False
        if not any(c.islower() for c in password):
            return False
        if not any(c.isdigit() for c in password):
            return False
        if not any(c in "!@#$%^&*()_+-=" for c in password):
            return False
        return True

    @staticmethod
    def sanitize_string(text):
        pattern = r"[<>&\"'/]"
        return re.sub(pattern, "", text).strip()


def sanity_check(pre=None, post=None, message="Sanity check failed"):
    def decorator(func):
        def wrapper(*args, **kwargs):
            # 1. Pre-execution sanity check
            if pre is not None and not pre(*args, **kwargs):
                raise ValueError(
                    f"[Pre-Check Failed] {message} in '{func.__name__}' "
                    f"with args={args}, kwargs={kwargs}"
                )

            # 2. Run the original function
            result = func(*args, **kwargs)

            # 3. Post-execution sanity check
            if post is not None and not post(result):
                raise ValueError(
                    f"[Post-Check Failed] {message} in '{func.__name__}' "
                    f"returned {result!r}"
                )

            return result

        # Manually preserve original function metadata (replaces functools.wraps)
        wrapper.__name__ = func.__name__
        wrapper.__doc__ = func.__doc__
        wrapper.__qualname__ = func.__qualname__
        wrapper.__module__ = func.__module__
        wrapper.__annotations__ = getattr(func, "__annotations__", {})

        return wrapper
    return decorator
