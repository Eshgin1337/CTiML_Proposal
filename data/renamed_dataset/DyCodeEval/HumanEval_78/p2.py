def f(a):
    """
    As part of a bank's fraud detection system, you need to analyze encoded transaction patterns from credit card activities. Each transaction generates a hexadecimal hash string where certain prime-valued digits indicate potential fraud risk markers. Your task is to create a function that receives a transaction's hexadecimal hash string and counts the number of hexadecimal digits that correspond to prime numbers, as these represent specific risk indicators in the fraud detection system. The hexadecimal digits in the hash can range from 0-9 and A-F (uppercase only), where A=10, B=11, C=12, D=13, E=14, and F=15. The digits that represent prime numbers in this system are 2, 3, 5, 7, B (11), and D (13), and each occurrence of these digits in the transaction hash contributes to the overall risk assessment. The function should handle empty strings and will only receive valid hexadecimal strings as input. This analysis is crucial for identifying potentially fraudulent transactions, where a higher count of prime-valued digits may indicate a higher risk level. For instance, a transaction hash of "ABED1A33" would return 4 prime indicators, while "2020" would return 2 prime indicators, helping the fraud detection team prioritize their investigations.
    

    """
    primes = ('2', '3', '5', '7', 'B', 'D')
    total = 0
    for i in range(0, len(a)):
        if a[i] in primes:
            total += 1
    return total
