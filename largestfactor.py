def largest_factor(n: int) -> int:
	if n % 2 == 0:
		return n // 2
	else:
		r = 3
		while r * r <= n:
			if n % r == 0:
				return n//r
			r+=2  
		return 1

print(largest_factor(21))