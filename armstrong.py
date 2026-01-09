def gen_armstrong_nums(start: int, limit: int) -> list[int]:
	return [n for n in range(start, limit) if is_armstrong(n)]

def is_armstrong(n: int) -> bool:
	return n == sum(to_power(digits(n), len(str(n))))

def to_power(xs: list[int], p: int) -> list[int]:
	return[x ** p for x in xs]

def digits(n: int) -> list[int]:
	return [int(ch) for ch in str(n)]

print(gen_armstrong_nums(100, 10000))