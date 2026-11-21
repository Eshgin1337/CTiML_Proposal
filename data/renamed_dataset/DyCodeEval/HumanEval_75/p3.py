def f(a):
    """
    Write a function that determines if a patient's daily movement pattern count can be decomposed into exactly three distinct risk categories, where each category represents a prime number of movements. The function should return true if the total number of recorded movements (which is less than 100) can be expressed as a product of three prime numbers, and false otherwise. This categorization helps medical staff identify potentially dangerous movement patterns and assess fall risks more accurately.
    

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
