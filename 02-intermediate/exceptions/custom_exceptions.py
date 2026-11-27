"""
Topic: custom_exceptions | Concept: exceptions | Stage: 02-intermediate
Run:   python3 02-intermediate/exceptions/custom_exceptions.py

Explore:
* Subclass Exception (not BaseException) for your own errors
* One base error per module/app, specific errors below it
* Extra attributes on the exception carry context
* Catching the base class catches every subclass
* ExceptionGroup and except* (3.11+) for several errors at once
"""


class AppError(Exception):
    """Base class for every error this app raises."""


class ValidationError(AppError):
    def __init__(self, field: str, message: str) -> None:
        super().__init__(f"{field}: {message}")
        self.field = field


class NotFoundError(AppError):
    pass


USERS = {1: "ann"}


def get_user(user_id: int) -> str:
    if user_id <= 0:
        raise ValidationError("user_id", "must be positive")
    if user_id not in USERS:
        raise NotFoundError(f"user {user_id} not found")
    return USERS[user_id]


def main() -> None:
    print("Topic: custom exceptions")

    for user_id in [1, 0, 7]:
        try:
            print(f"get_user({user_id}) = {get_user(user_id)}")
        except ValidationError as err:
            print(f"get_user({user_id}) invalid -> field={err.field!r}, msg={err}")
        except AppError as err:  # catches NotFoundError too
            print(f"get_user({user_id}) app error -> {type(err).__name__}: {err}")

    try:
        raise ExceptionGroup("batch failed", [ValidationError("x", "bad"), NotFoundError("y")])
    except* ValidationError as group:
        print(f"except* ValidationError: {[str(e) for e in group.exceptions]}")
    except* NotFoundError as group:
        print(f"except* NotFoundError: {[str(e) for e in group.exceptions]}")


if __name__ == "__main__":
    main()
