import math

def f(a, b):
    """
    A bank's fraud detection system monitors credit card transactions across multiple customer accounts. Each customer's transaction history is represented as a sequence of flags, where each flag (1) indicates a suspicious transaction that requires investigation. The fraud analysis team can investigate a limited number of suspicious transactions simultaneously in each processing batch. Given a transaction pattern matrix where each row represents a different customer's transaction timeline and contains binary indicators (0 for normal, 1 for suspicious transactions), determine the minimum number of investigation batches needed to review all flagged transactions. Each batch can process up to a specified threshold number of suspicious transactions at once. The goal is to efficiently allocate the fraud team's resources while ensuring all suspicious activities are properly investigated. For example, if a customer has four transactions in their history and two are flagged as suspicious, these would need to be included in the total count of investigation batches required. The system must process all suspicious transactions across all customer accounts, optimizing the number of investigation cycles needed while respecting the processing capacity per batch. The solution should help the bank's fraud team efficiently organize their investigation workflow while maintaining thorough coverage of all suspicious activities.
    

    """
    return sum([math.ceil(sum(arr)/b) for arr in a])
