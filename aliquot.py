def aliquot_sumA(n: int) -> int:
	aliq = 1
	factor = 2 
	while factor * factor <n:
		if n % factor == 0:
			aliq += factor + n//factor 
		factor +=1 
	if n==factor * factor :
		aliq += factor 
	return aliq  

print(aliquot_sumA(6))