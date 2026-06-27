from src.utils import *
from src.BaseASTParser import BaseASTParser


class Optimiser(BaseASTParser):
    def __init__(self, AST: ASTType):
        super().__init__(AST)
        self.result: ASTType = []
        self.move_chain: int = 0

    def add(self, func: str, inp: TOKEN_VALUE):
        self.result.append((func, inp))

    def optimise(self):
        while True:
            self.index += 1
            func, inp = self.get_current()
            if not (func and inp):  # Next token is empt
                self.compiling = False
                break

            match func:
                case "mv":
                    inp = cast(int, inp)
                    next_func, _ = self.get_next()
                    self.move_chain += inp
                    if next_func == "mv":
                        continue
                    self.add("mv", self.move_chain)
                case _:
                    print(f"Skipping unknown token: ({func}, {inp})")

        return self.result
