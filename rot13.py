def rot13(text: str) -> str:
    return ''.join([rot13char(ch) for ch in text])

def rot13char(ch: str) -> str:
    alpha = "abcdefghijklmnopqrstuvwxyz"
    letters = alpha + alpha.upper()
    letters = letters * 2  # To handle wrapping around
    loc = letters.find(ch)
    if loc == -1:
        return ch
    else:
        return letters[loc + 13]

print(rot13("hello"))
