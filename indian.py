ones = {
    1: "one", 2: "two", 3: "three", 4: "four", 5: "five",
    6: "six", 7: "seven", 8: "eight", 9: "nine"
}

under_20 = {
    11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen", 15: "fifteen",
    16: "sixteen", 17: "seventeen", 18: "eighteen", 19: "nineteen"
}

tens = {
    10: "ten", 20: "twenty", 30: "thirty", 40: "forty", 50: "fifty",
    60: "sixty", 70: "seventy", 80: "eighty", 90: "ninety"
}

def two_digit_word(n: int) -> str:
    if n == 0:
        return ""
    elif n <= 9:
        return ones[n]
    elif 11 <= n <= 19:
        return under_20[n]
    elif n in tens:
        return tens[n]
    else:
        return tens[n - n % 10] + " " + ones[n % 10]

def to_indian(num: int) -> str:
    if num == 0:
        return "zero"

    words = []

    crore = num // 10000000
    if crore != 0:
        words.append(two_digit_word(crore) + " crore")
    num %= 10000000

    lakh = num // 100000
    if lakh != 0:
        words.append(two_digit_word(lakh) + " lakh")
    num %= 100000

    thousand = num // 1000
    if thousand != 0:
        words.append(two_digit_word(thousand) + " thousand")
    num %= 1000

    hundred = num // 100
    if hundred != 0:
        words.append(ones[hundred] + " hundred")
    num %= 100

    if num != 0:
        if words:
            words.append("and")
        words.append(two_digit_word(num))

    return " ".join(words)


print(to_indian(10239))
