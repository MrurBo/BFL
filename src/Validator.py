from src.utils import *
from src.BaseASTParser import BaseASTParser


class Validator(BaseASTParser):
    def __init__(self, AST: ASTType):
        super().__init__(AST)

    def validate(self):
        while True:
            self.index += 1

            func, inp = self.get_current()
            if not (func and inp):  # Next token is empty
                if self.index < len(self.AST):
                    raise EmptyTokenError(f"Token at index {self.index} is empty.")
                return
            match func:
                case "mv":
                    expect_type(inp, int)
                case _:
                    raise InvalidFuncWarn(f'"{func}" Is not a valid function type.')
