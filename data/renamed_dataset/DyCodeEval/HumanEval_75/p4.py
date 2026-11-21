def f(a):
    """
    Design a function for the content recommendation system that determines if a post's engagement score represents balanced user interaction by checking if it can be decomposed into exactly three prime engagement metrics. The function should return true if the engagement score (which is always less than 100) is the product of three prime numbers, and false otherwise. This validation ensures that recommended content has received meaningful interaction across three distinct engagement categories rather than being skewed by a single type of interaction.
    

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
