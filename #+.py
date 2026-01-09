STAR, SPACE = "*", " "
SHARP, PLUS = "#", "+"
LF, BS = "\n", "\b"
START, REPEAT, STOP = SHARP, PLUS + PLUS, BS + SHARP

WIDTH = 60

def pattern(size: int) -> list[str]:
    return [line(i) for i in range(size)]

def line(k: int) -> str:
    return start(START, k) + repeat(REPEAT, k) + stop(STOP, k)

def start(atom: str, k: int) -> str:
    return atom

def repeat(atom: str, k: int) -> str:
    return k * atom

def stop(atom: str, k: int) -> str:
    return atom

def make_pyramid(size: int) -> str:
    return LF.join(line.center(WIDTH) for line in pattern(size))


print(make_pyramid(7))
