def nearest_to(amt:float,demon:int)->int:
	return int(0.5+amt/demon)*demon 

amt = 47.33
demon = 5
print(nearest_to(amt, demon))