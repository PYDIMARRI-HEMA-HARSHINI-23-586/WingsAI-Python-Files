def to_arabic(roman: str) -> int:
    converter = {'M': 1000, 'D': 500, 'C': 100, 'L': 50, 'X': 10, 'V': 5, 'I': 1}
    roman = roman.replace("CM", "DCCCC").replace("CD", "CCCC")
    roman = roman.replace("XC", "LXXXX").replace("XL", "XXXX")
    roman = roman.replace("IX", "VIIII").replace("IV", "IIII")
    return sum(converter[ch] for ch in roman)

print(to_arabic("MMXXV")) 