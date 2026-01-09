def is_power2(n: int) -> bool:
	return n > 0 and (n & (n-1)) ==0 
n = 45
print(is_power2(n))