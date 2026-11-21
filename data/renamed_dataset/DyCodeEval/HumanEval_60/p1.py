def f(a: int):
    """
    Given a sequence of consecutive transactions in a fraud detection system's monitoring window, calculate the cumulative risk score by adding up the individual risk ratings from the first transaction to the nth transaction in the sequence. The risk score for each transaction is represented by its position in the sequence, with the first transaction having a risk score of 1, the second having 2, and so on.
    
    >>>f(30)
    465
    >>>f(100)
    5050
    >>>f(5)
    15
    >>>f(10)
    55
    >>>f(1)
    1
    """
    return sum(range(a + 1))
