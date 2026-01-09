def aliquot_sumA(n: int) -> int:
    aliq = 1  # 1 is a proper divisor of any number > 1
    factor = 2 
    while factor * factor < n:
        if n % factor == 0:
            aliq += factor + n // factor 
        factor += 1
    if factor * factor == n:
        aliq += factor
    return aliq

def classify_numbers(n: int) -> str:
    aliq_sum = aliquot_sumA(n)
    if aliq_sum == n:
        return "Perfect Number"
    elif aliq_sum < n:
        return "Deficient Number"
    else:
        return "Abundant Number"


n = 12
print(classify_numbers(n))  # Should print "Abundant Number"
