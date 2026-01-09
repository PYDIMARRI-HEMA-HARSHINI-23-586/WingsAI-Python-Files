def largest_prime_factor(n: int) -> int:
    # Remove all factors of 2 first
    while n % 2 == 0:
        max_prime = 2
        n //= 2
    
    # Now check odd factors starting from 3
    factor = 3
    while factor * factor <= n:  # Only check up to sqrt(n)
        while n % factor == 0:
            max_prime = factor
            n //= factor
        factor += 2  # Skip even numbers
    
    # If n is still > 2, it itself is prime
    if n > 2:
        max_prime = n
    
    return max_prime

print(largest_prime_factor(13195))         
