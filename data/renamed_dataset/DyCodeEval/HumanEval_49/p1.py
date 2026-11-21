def f(a: int, b: int):
    """
    Calculate the predicted number of emergency room patients after a doubling cycles of arrivals during peak hours, adjusted to stay within the hospital's maximum capacity limit b, where the result represents the actual manageable patient load. The calculation must account for exponential growth (2^a) while ensuring the final number fits within the hospital's resource constraints through modulo b operation.
    
    >>>f(3, 5)
    3
    >>>f(1101, 101)
    2
    >>>f(0, 101)
    1
    >>>f(3, 11)
    8
    >>>f(100, 101)
    1
    """
    ret = 1
    for i in range(a):
        ret = (2 * ret) % b
    return ret
