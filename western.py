def convertToWords(n):
    if n == 0:
        return "Zero" 

    units = [
        "", "One", "Two", "Three",
        "Four", "Five", "Six", "Seven",
        "Eight", "Nine", "Ten", "Eleven",
        "Twelve", "Thirteen", "Fourteen", "Fifteen",
        "Sixteen", "Seventeen", "Eighteen", "Nineteen"
    ]

    tens = [
        "", "", "Twenty", "Thirty", "Forty",
        "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"
    ]

    multiplier = ["", "Thousand", "Million", "Billion"]
    res = ""
    group = 0

    while n > 0:
        if n % 1000 != 0:
            value = n % 1000
            temp = ""

            if value >= 100:
                temp = units[value // 100] + " Hundred "
                value %= 100

            if value >= 20:
                temp += tens[value // 10] + " "
                value %= 10

            if value > 0:
                temp += units[value] + " "

            temp += multiplier[group] + " "
            res = temp + res

        n //= 1000
        group += 1

    return res.strip()


n = 2147483647
print(convertToWords(n))
