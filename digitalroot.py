def digital_root(n: int) -> int:
	if n == 0:
		return 0
	else:
		return 1 + (n-1)%9
	
print(digital_root(16))