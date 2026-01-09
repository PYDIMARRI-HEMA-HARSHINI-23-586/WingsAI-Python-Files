import random 

def get_random_number(low: int, high: int) -> int:
    return random.randint(low, high)

# Example usage:
print(get_random_number(1, 100))
