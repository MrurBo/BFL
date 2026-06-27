from src.utils import *


class BaseASTParser:
    def __init__(self, AST: ASTType):
        self.index = -1
        self.AST = AST

    def get_at_index(self, i: int) -> tuple[str, TOKEN_VALUE] | tuple[None, None]:
        token = get_from_list(self.AST, i, None)
        if token:
            return token
        return (None, None)

    def get_next(self):
        return self.get_at_index(self.index + 1)

    def get_previous(self):
        return self.get_at_index(self.index - 1)

    def get_current(self):
        return self.get_at_index(self.index)

    def handle_func(self, func: str, inp: TOKEN_VALUE):
        match func:
            case "mv":
                return cast(int, inp)
            case _:
                raise InvalidFuncWarn("")
