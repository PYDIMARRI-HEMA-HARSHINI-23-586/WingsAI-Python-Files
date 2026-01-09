def is_leap(yyyy: int) -> bool:
    if yyyy % 100 == 0:
        return yyyy % 400 == 0
    else:
        return yyyy % 4 == 0

def leap_adj(mon: str, yyyy: int) -> int:
    # Leap day affects days after Feb
    return 1 if mon == "FEB" and is_leap(yyyy) else 0

COMMA, SPACE = ",", " "

def to_julian(s: str) -> int:
    days_upto = {
        "JAN": 0, "FEB": 31, "MAR": 59, "APR": 90, "MAY": 120,
        "JUN": 151, "JUL": 181, "AUG": 212, "SEP": 243, "OCT": 273,
        "NOV": 304, "DEC": 334
    }
    # Clean up the input string: remove commas, strip spaces, split
    parts = s.replace(COMMA, SPACE).split()
    dd = int(parts[0])
    mon = parts[1].upper()[:3]
    yyyy = int(parts[2])
    return yyyy * 1000 + dd + leap_adj(mon, yyyy) + days_upto[mon]

print(to_julian("12, JAN 1990"))         # Example: 19900012
print(to_julian("7, FEBRUARY 2004"))     # Leap year adjustment
print(to_julian("14, March, 2012"))      # Mixed commas handled
print(to_julian("14 december 2025"))     # Lowercase month handled
