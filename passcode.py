from itertools import permutations as nPr

# Sample input combos (like successful login attempts revealing partial order)
combo_lines = [
    "319", "680", "180", "690", "129", "620", "762", "689",
    "762", "318", "368", "710", "720", "710", "629", "168",
    "160", "689", "716", "731", "736", "729", "316", "729",
    "729", "710", "769", "290", "719", "680", "318", "389",
    "162", "289"
]

# Convert each line to a tuple of chars
combos = set(tuple(line.strip()) for line in combo_lines)

# Grab the first, middle, and last digits
firsts = {a[0] for a in combos}
lasts = {a[2] for a in combos}
middles = {a[1] for a in combos}

# Find positions where digits *only* appear in one place
only_firsts = firsts - (middles | lasts)
only_lasts = lasts - (firsts | middles)

# All unique digits involved
digits = sorted(firsts | middles | lasts)

# Generate candidate passcodes
from itertools import permutations
candidates = [''.join(_) for _ in permutations(digits)]

# Functions to validate if each combo is in order
def isinorder(passcode: str, combo: str) -> bool:
    return passcode.find(combo[0]) < passcode.find(combo[1]) < passcode.find(combo[2])

def all_inorder(passcode: str, combos: list[str]) -> bool:
    return all(isinorder(passcode, combo) for combo in combos)

# Filter candidates
valid_passcodes = [code for code in candidates if all_inorder(code, combos)]


print("Valid Passcodes:")
for code in valid_passcodes:
    print(code)
