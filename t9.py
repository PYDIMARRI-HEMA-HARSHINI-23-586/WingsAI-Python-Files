# Reverse T9 map: letter -> digit
letter_to_digit = {
    **dict.fromkeys(['a','b','c'], '2'),
    **dict.fromkeys(['d','e','f'], '3'),
    **dict.fromkeys(['g','h','i'], '4'),
    **dict.fromkeys(['j','k','l'], '5'),
    **dict.fromkeys(['m','n','o'], '6'),
    **dict.fromkeys(['p','q','r','s'], '7'),
    **dict.fromkeys(['t','u','v'], '8'),
    **dict.fromkeys(['w','x','y','z'], '9'),
}

def word_to_number(word: str) -> str:
    return ''.join(letter_to_digit.get(ch, '') for ch in word.lower())


number_map = {}

with open("sowpod.txt") as f:
    for word in f:
        word = word.strip().lower()
        number = word_to_number(word)
        if number:  # skip words with weird chars
            number_map.setdefault(number, []).append(word)

phone_number = "7207196367"

found_words = []

# Check all substrings of phone_number against number_map keys
for length in range(1, len(phone_number)+1):
    for start in range(len(phone_number)-length+1):
        sub_num = phone_number[start:start+length]
        if sub_num in number_map:
            for w in number_map[sub_num]:
                found_words.append((w, start, start+length-1))

print(f"Words found in your number '{phone_number}':")
for w, start, end in found_words:
    print(f" - '{w}' at digits {start+1} to {end+1}")
