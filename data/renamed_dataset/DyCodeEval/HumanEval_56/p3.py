def f(a: str):
    """
    In a bank's fraud detection system, each transaction undergoes a series of security validation checks represented by a sequence of tokens. Each validation check begins with an initiation token and must be properly closed with a completion token, where an initiation is marked by "<" and completion by ">". Determine if all security validation checks in the transaction processing sequence are properly completed by verifying that each initiation token has a corresponding completion token in the correct order. Return True if all validation checks are properly completed, and False otherwise.
    
    >>>f("<")
    False
    >>>f("<>")
    True
    >>>f("<<><>>")
    True
    >>>f("><<>")
    False
    """
    depth = 0
    for b in a:
        if b == "<":
            depth += 1
        else:
            depth -= 1
        if depth < 0:
            return False
    return depth == 0
