import math

def f(a, b):
    """
    A bank needs to implement an efficient fraud investigation system across multiple customer accounts. The bank maintains a transaction monitoring matrix where each row represents a different customer's transaction timeline, and each marked position (1) indicates a flagged suspicious transaction that requires investigation. The bank's fraud investigation team can process a limited number of suspicious transactions simultaneously in each investigation cycle. Given the transaction monitoring matrix and the investigation team's processing capacity per cycle, determine the minimum number of investigation cycles needed to review all suspicious transactions. For example, if a customer has multiple suspicious transactions and the team can investigate 2 cases per cycle, they might need multiple cycles to complete that customer's review. The investigation must be thorough, meaning all flagged transactions must be reviewed. The system needs to work with any number of customers between 1 and 100, with each customer having up to 100 recorded transaction points. The processing capacity per cycle can range from 1 to 10 suspicious transactions, and each transaction point is either flagged as suspicious (1) or normal (0).
    

    """
    return sum([math.ceil(sum(arr)/b) for arr in a])
