STAR, SPACE = "*", " "
LF = "\n"
WIDTH = 40  # Adjust for centering

START, REPEAT, STOP = STAR, SPACE + STAR, ''

# Generate list of pyramid/diamond lines
def pattern(size: int) -> list[str]:
    return [line(i + 1) for i in range(size)]  # Start from 1 star

# Build a single line with spaces between stars
def line(k: int) -> str:
    return start(START, k) + repeat(REPEAT, k - 1) + stop(STOP, k)

def start(atom: str, k: int) -> str:
    return atom

def repeat(atom: str, k: int) -> str:
    return k * atom

def stop(atom: str, k: int) -> str:
    return atom

# Make center-aligned pyramid
def make_pyramid(size: int) -> str:
    return LF.join(line(i).center(WIDTH) for i in range(1, size + 1))

# Make a center-aligned diamond
def make_diamond(size: int) -> str:
    half = size // 2 if size % 2 == 0 else (size + 1) // 2
    top = pattern(half)
    bottom = pattern(size - half)[::-1]
    diamond = top + bottom
    return LF.join(l.center(WIDTH) for l in diamond)



print("\nDiamond:\n")
print(make_diamond(8))
