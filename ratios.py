def transform(loaves: list[int]) -> str:
    def oe(k: int) -> str:
        return "E" if k % 2 == 0 else "o"
    return ''.join(oe(k) for k in loaves)

def distribute(oes: str) -> int:
    if len(oes) == 0:
        return 0
    elif oes[0] == 'E':
        return distribute(oes[1:])
    elif oes.startswith("oo"):
        return 2 + distribute(oes[2:])
    else:
        return 2 + distribute('o' + oes[2:])

def how_many(loaves: list[int]) -> str:
    if sum(loaves) % 2 == 1:
        return "NO"
    else:
        return str(distribute(transform(loaves)))

print(how_many([2, 3, 4, 5, 6])) 