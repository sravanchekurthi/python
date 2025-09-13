def get_primes_up_to(n):
    """Return a list of all prime numbers up to n (inclusive)."""
    if n < 2:
        return []

    # Initialize a boolean array indicating primality
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False

    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            # Mark multiples of i as non-prime
            for j in range(i*i, n+1, i):
                is_prime[j] = False

    # Extract prime numbers
    return [i for i, prime in enumerate(is_prime) if prime]


print(get_primes_up_to(100))
