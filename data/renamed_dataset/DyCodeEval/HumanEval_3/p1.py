from typing import List

def f(a: List[int]) -> bool:
    """
    As part of a loan application review process, you need to analyze a customer's historical banking transactions to assess their cash management behavior. Given a sequence of transactions where positive values represent deposits and negative values represent withdrawals, determine if the customer has ever experienced an account overdraft. Starting with a zero balance, process each transaction chronologically and identify if the running balance ever becomes negative. This analysis will help evaluate the customer's creditworthiness and risk of default.
    
    >>>f([1, 2, 3])
    False
    >>>f([1, 2, -4, 5])
    True
    """
    balance = 0

    for op in a:
        balance += op
        if balance < 0:
            return True

    return False
