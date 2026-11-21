def f(a, b):
    """
    As part of a credit card fraud detection system, you need to implement a validation function that analyzes suspicious transaction patterns against known legitimate transactions. The function receives two lists: a sequence of suspicious transaction amounts and a reference list of verified transaction amounts. Your task is to determine if the suspicious transactions can be validated by exchanging amounts with the reference list to create a pattern where all suspicious transactions match the legitimate pattern (represented by even-numbered amounts). The system should return "YES" if it's possible to validate all suspicious transactions through exchanges with the reference list, and "NO" if such validation is impossible. The validation process can perform any number of exchanges between the suspicious and reference transactions to achieve a valid pattern. Both transaction lists will always contain at least one transaction amount, and your goal is to determine if the suspicious transactions can be made to follow the legitimate pattern through these exchanges.
    

    """
    odd = 0
    even = 0
    for i in a:
        if i%2 == 1:
            odd += 1
    for i in b:
        if i%2 == 0:
            even += 1
    if even >= odd:
        return "YES"
    return "NO"
            
