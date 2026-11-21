def f(a, b):
    """
    Given a delivery route sequence and a set of blocked checkpoints, develop a system to determine if the remaining accessible route allows for a bidirectional delivery path. The route sequence is represented as a string where each character represents a unique delivery checkpoint, while blocked checkpoints are provided in a separate string of characters. After removing all blocked checkpoints from the original route, determine if the remaining route sequence can be traversed in either forward or reverse order identically, making it a viable two-way delivery path. Return both the modified route sequence and a boolean indicating whether the remaining route supports bidirectional travel.
    

    """
    a = ''.join([char for char in a if char not in b])
    return (a,a[::-1] == a)
