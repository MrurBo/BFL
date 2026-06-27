from src.utils import *
from src.Validator import Validator
from src.Optimiser import Optimiser
from src.Compiler import Compiler


class BFC:
    def __init__(self):
        self.AST: ASTType = []
        self.pointer = 0

    def goto(self, v: int):
        self.move(v - self.pointer)

    def move(self, n: int):
        self.pointer += n
        self.AST.append(("mv", n))

    def alloc_var(self):
        pass

    def compile(self):
        Validator(self.AST).validate()
        print("Valid AST!")
        optimised_AST = Optimiser(self.AST).optimise()
        compiler = Compiler(optimised_AST)
        return compiler.compile()
