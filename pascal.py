def next_row(row: list[int]) -> list[int]:
    return [ a + b for a, b in zip([0]+row, row+[0])]

print(next_row([1]))
print(next_row(next_row(next_row([1, 1]))))