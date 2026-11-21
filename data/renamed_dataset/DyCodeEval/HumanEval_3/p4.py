from typing import List

def f(a: List[int]) -> bool:
    """
    As part of the loan pre-qualification process, you need to analyze a customer's historical banking transactions to identify any instances of overdraft. Given a chronological sequence of financial transactions where positive values represent deposits and negative values represent withdrawals, determine if the customer has ever had insufficient funds in their account. Starting with a zero balance, examine each transaction in order and identify if the running balance ever falls below zero. This analysis will help assess the customer's cash flow management and creditworthiness for loan approval.
    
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
