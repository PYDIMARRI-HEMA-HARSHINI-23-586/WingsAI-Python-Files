def is_prime(n: int) -> bool:
	if n in {2, 3, 5}:
		return True 
	elif n % 2 == 0:
		return False 
	else:
		r=3
		while r * r <= n:
			if n % r == 0:
				return False 
			r+=2  
		return True

print(is_prime(86))