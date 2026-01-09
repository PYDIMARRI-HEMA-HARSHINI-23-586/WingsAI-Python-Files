def inv(f, n: int) -> bool:
    r = 0
    while f(r) < n:
        r += 1
    return f(r) == n

def triangular(k: int) -> int:
    return k * (k + 1) // 2

def square(k: int) -> int:
    return k * k

def power2(k: int) -> int:
    return 2 ** k

# Example usage:


m = 91
print(f"{m} is triangular? {inv(triangular, m)}")  # True (13th triangular number)

x = 16
print(f"{x} is square? {inv(square, x)}")  # True, 4*4=16

y = 32
print(f"{y} is power of 2? {inv(power2, y)}")  # True, 2^5=32
