def f(a):
    """
    Design a content moderation function that determines if a post's risk score represents a critical threat level by checking if it can be decomposed into exactly three prime risk factors. The function should analyze scores between 1 and 100, returning true if the score is a product of exactly three prime numbers and false otherwise. This classification helps identify posts that exhibit specific combinations of risk indicators in the content moderation system.
    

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
