import random

"""
    This file contains all the discrete math functions used in the implementation.
"""

# Tests the primality of a number using the Miller-Rabin test
def miller_rabin_prime(n: int) -> bool:
    
    # Base cases:
    if n < 2:
        return False
    if n <= 3:
        return True
    if n % 2 == 0:
        return False

    # Set out S and D
    d = n-1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    
    # Repeat for 20 iterations
    for _ in range(20):
        a = random.randrange(2, n-2)
        x = pow(a, d, n)

        # First Fermat's test
        if x == 1 or x == n-1:
            continue

        # The next s-1 Fermat's tests
        passed = False
        for _ in range(0, s-1):
            x = pow(x, 2, n)
            if x == n-1:
                passed = True
                break
        
        if not passed:
            return False

    return True


# Generates a n-bit long prime number
def gen_n_bit_prime(n: int) -> int:

    while True:
        # Generates a random number with n bits
        x = random.getrandbits(n)
        x |= (1 << (n-1))
        x |= 1

        # Check if x is divisable with the first few primes
        for p in [2,  3,   5,   7,  11,  13,  17,  19,  23,  29,
                 31, 37,  41,  43,  47,  53,  59,  61,  67,  71,
                 73, 79,  83,  89,  97,  101, 103, 107, 109, 113,
                127, 131, 137, 139, 149, 151, 157, 163, 167, 173,
                179, 181, 191, 193, 197, 199, 211, 223, 227, 229,
                233, 239, 241, 251, 257, 263, 269, 271, 277, 281,
                283, 293, 307, 311, 313, 317, 331, 337, 347, 349,
                353, 359, 367, 373, 379, 383, 389, 397, 401, 409,
                419, 421, 431, 433, 439, 443, 449, 457, 461, 463,
                467, 479, 487, 491, 499]:
            if x % p == 0:
                continue
    
        # Do the miller-rabin test to determine wether the number is prime
        is_prime = miller_rabin_prime(x)
        if is_prime:
            return x


# Euclidian algorithm for finding the greatest common divisor
def euc_gcd(a: int, b: int) -> int:
    while b != 0:
        a, b = b, a % b
    return a


# Extended euclidian algorithm for calculating Bézouts identity (ax + by = gcd(a, b)), returns (gcb(a, b), a, b)
def ext_euc_gcd(a: int, b: int) -> tuple:
    if a == 0:
        return (b, 0, 1)
    g, x1, y1 = ext_euc_gcd(b % a, a)
    x = y1 - (b//a)*x1
    y = x1
    return (g, x, y)

    
# Calculates the mod inverse of a mod m
def mod_inv(a: int, m: int) -> int:
    g, x, y = ext_euc_gcd(a, m)
    if g != 1:
        return None
    return (x % m + m) % m


# Shell function of euc_gcd; checks is a and b are coprime together
def is_coprime(a: int, b: int) -> bool:
    return euc_gcd(a, b) == 1
