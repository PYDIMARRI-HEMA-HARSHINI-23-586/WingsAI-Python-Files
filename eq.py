def reformat1(poly: str) -> str:
    terms = [term.strip() for term in poly.replace("-", "+-").split("+")]
    return '+'.join(terms[::-1]).replace("+-", "-")

print(reformat1("3x+2y-7z")) 