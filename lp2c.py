def is_p2(n: int) -> bool:
    return n != 0 and (n & (n - 1)) == 0

def next_collatz(k: int) -> int:
    return k // 2 if k % 2 == 0 else 3 * k + 1

def collatz_power2(n: int) -> int:
    if n in [1, 2, 4]:
        return 4
    elif is_p2(n):
        return n
    else:
        return collatz_power2(next_collatz(n))

print(collatz_power2(7)) 