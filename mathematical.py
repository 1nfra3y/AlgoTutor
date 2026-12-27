def euclidean_gcd(a, b):

    # Continue until the second number becomes zero
    while b != 0:

        # Calculate the remainder when a is divided by b
        remainder = a % b

        # Update a and b for the next iteration
        a = b
        b = remainder

    # The remaining value of a is the GCD
    return abs(a)

#Mathematical testing

if __name__ == "__main__":

    print(euclidean_gcd(48, 18))
    print(euclidean_gcd(100, 25))
    print(euclidean_gcd(17, 13))



def sieve_of_eratosthenes(n):

    # Handle inputs smaller than the first prime number
    if n < 2:
        return []

    # Initially assume every number is prime
    is_prime = [True] * (n + 1)

    # 0 and 1 are not prime numbers
    is_prime[0] = False
    is_prime[1] = False

    # Check potential prime factors up to sqrt(n)
    p = 2

    while p * p <= n:

        # Only eliminate multiples if p is prime
        if is_prime[p]:

            # Start at p² because smaller multiples
            # have already been eliminated
            for multiple in range(p * p, n + 1, p):
                is_prime[multiple] = False

        # Move to the next potential prime
        p += 1

    # Collect all numbers still marked as prime
    primes = []

    for i in range(2, n + 1):
        if is_prime[i]:
            primes.append(i)

    return primes

if __name__ == "__main__":
    print(sieve_of_eratosthenes(30))
