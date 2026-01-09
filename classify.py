def is_ascending(text: str) -> bool:
    return all(a < b for (a, b) in zip(text, text[1:]))

def is_descending(text: str) -> bool:
    return all(a > b for (a, b) in zip(text, text[1:]))

def transform(text: str) -> str:
    def relation(a: str, b: str) -> str:
        if a < b:
            return "<"
        elif a == b:
            return "="
        else:
            return ">"
    return ''.join(relation(x, y) for (x, y) in zip(text, text[1:]))

def squeeze(s: str) -> str:
    if len(s) < 2:
        return s
    elif s[0] == s[1]:
        return squeeze(s[1:])  # skip duplicates
    else:
        return s[0] + squeeze(s[1:])

def classify(text: str) -> str:
    sig = squeeze(transform(text))
    if sig == "<":
        return 'A'  # Ascending
    elif sig == ">":
        return 'D'  # Descending
    elif sig == "<>":
        return 'P'  # Peak
    elif sig == "><":
        return 'V'  # Valley
    else:
        return 'X'  # None

print(classify("abbc"))