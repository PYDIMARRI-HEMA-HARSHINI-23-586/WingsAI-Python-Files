from collections import Counter

def count_character_frequencies(text):
    return Counter(text)

def display_frequencies(frequency_dict):
    print("📊 Character Frequency Count:\n")
    for character, count in frequency_dict.items():
        if character == " ":
            print("'space'   :", count)
        elif character == "\n":
            print("'newline' :", count)
        elif character == "\t":
            print("'tab'     :", count)
        else:
            print(f"'{character}'    :", count)

def display_top_common(frequency_dict, top_n=8):
    print(f"\n🔥 Top {top_n} Most Common Characters:\n")
    for character, count in frequency_dict.most_common(top_n):
        label = (
            'space' if character == " " else
            'newline' if character == "\n" else
            'tab' if character == "\t" else
            character
        )
        print(f"{repr(label):>10} : {count}")

# Sample paragraph input
sample_paragraph = """
Life is like a code block — sometimes messy, sometimes neat,
but always better when debugged with friends.
"""

# Count characters
char_counts = count_character_frequencies(sample_paragraph)

# Display full frequency table
display_frequencies(char_counts)

# Display top 8 characters
display_top_common(char_counts)
