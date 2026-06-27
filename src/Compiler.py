from src.utils import *
from src.BaseASTParser import BaseASTParser


class Compiler(BaseASTParser):
    def __init__(self, AST: ASTType):
        super().__init__(AST)
        self.result: list[str] = []
        self.compiling = True

    def add(self, code: str, description: str):
        self.result.append(code + " # " + description)

    def compile_one(self):
        func, inp = self.get_current()
        if not (func and inp):  # Next token is empt
            self.compiling = False
            return

        match func:
            case "mv":
                inp = cast(int, inp)
                if inp > 0:
                    self.add(">" * inp, f"MV {inp}")
                elif inp < 0:
                    self.add("<" * abs(inp), f"MV {inp}")

            case _:
                print(f"Skipping unknown token: ({func}, {inp})")

    def compile(self):
        print(self.AST)
        while self.compiling:
            self.index += 1
            self.compile_one()
        return "\n".join(self.result)
