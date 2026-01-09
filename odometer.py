from itertools import combinations

def generate_ascending_odometer_numbers():
    ascending_numbers = []
    digits = '123456789'
    for length in range(1, 10):
        for combo in combinations(digits, length):
            number = int(''.join(combo))
            ascending_numbers.append(number)
    return ascending_numbers

def get_odometer_tick_distance(start: int, end: int) -> int | str:
    valid_readings = generate_ascending_odometer_numbers()
    
    if start not in valid_readings or end not in valid_readings:
        return "Invalid Values"
    
    start_index = valid_readings.index(start)
    end_index = valid_readings.index(end)
    total = len(valid_readings)

    distance = (end_index - start_index) % total
    return distance

# Test inputs
start_reading = 2467
end_reading = 2459

ticks = get_odometer_tick_distance(start_reading, end_reading)
print(f"Ticks from {start_reading} to {end_reading}: {ticks}")
