def f(a: int) -> int:
    """
    Find the largest group size that allows all students in a class to be evenly divided into equal intervention groups, while being smaller than the total class size.
    
    >>>f(15)
    5
    """
    for i in reversed(range(a)):
        if a % i == 0:
            return i
