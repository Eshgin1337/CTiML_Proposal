def f(a):
    """
    Write a function to verify if a given security code length can be decomposed into exactly three distinct prime factors for the bank's multi-factor authentication system. The function should return true only if the code length is a product of three different prime numbers, and false otherwise. The security code length must be less than 100 to maintain user convenience while ensuring robust security through prime number properties.
    

    """
    def is_prime(n):
        for j in range(2,n):
            if n%j == 0:
                return False
        return True

    for i in range(2,101):
        if not is_prime(i): continue
        for j in range(2,101):
            if not is_prime(j): continue
            for k in range(2,101):
                if not is_prime(k): continue
                if i*j*k == a: return True
    return False
