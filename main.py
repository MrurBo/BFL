from src.BFC import BFC

ALLOC_SPACE = 256


if __name__ == "__main__":
    bfc = BFC()
    bfc.move(10)
    bfc.move(-5)
    bfc.move(20)
    bfc.goto(100)
    print(bfc.compile())
