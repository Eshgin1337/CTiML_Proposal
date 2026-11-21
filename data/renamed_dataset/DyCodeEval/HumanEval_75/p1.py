def f(a):
    """
    Design a function that determines if a student's risk score is derived from the multiplication of exactly three prime performance factors. The function should return true if the given risk score (0-100) can be decomposed into exactly three prime factors representing attendance, academic performance, and engagement metrics, and false otherwise. For example, a risk score of 30 (2 * 3 * 5) would return true, as it represents valid prime factor combinations of student performance indicators.
    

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
