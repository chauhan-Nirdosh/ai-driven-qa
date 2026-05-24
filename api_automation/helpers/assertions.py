from .validators import ValidationError


def assert_true(cond: bool, message: str = "Assertion failed"):
    if not cond:
        raise AssertionError(message)


def assert_validation(fn, *args, **kwargs):
    try:
        return fn(*args, **kwargs)
    except ValidationError as exc:
        raise AssertionError(str(exc))
