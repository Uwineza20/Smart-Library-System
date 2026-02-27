from functools import wraps
from datetime import datetime


def track_access(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        timestamp = datetime.now().isoformat(timespec="seconds")
        print(f"[{timestamp}] {func.__name__} called ")
        print(f"agr = {args[1:]} , kwargs = {kwargs}")
        return func(*args, **kwargs)

    return wrapper


def permission_check(required_role):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            user_role = kwargs.get("user_role")
            if user_role != required_role:
                raise PermissionError(
                    f"{required_role} role required to excute {func.__name__}"
                )
            return func(*args, **kwargs)

        return wrapper

    return decorator

