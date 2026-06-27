from typing import cast, Any, TypeVar  # pyright: ignore[reportUnusedImport]
from src.Exceptions import *

T = TypeVar("T")


def expect_type(value: Any, expected_type: type[T]) -> T:
    if isinstance(value, expected_type):
        return value

    raise CompileError("Type for function is invalid.")


def get_from_list(list: list[Any], index: int, default: Any):
    try:
        return list[index]
    except IndexError:
        return default


TOKEN_VALUE = str | int
ASTType = list[tuple[str, TOKEN_VALUE]]
