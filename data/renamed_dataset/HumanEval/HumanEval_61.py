def f(a: str):
    """ a is a string of "(" and ")".
    return True if every opening bracket has a corresponding closing bracket.

    >>> f("(")
    False
    >>> f("()")
    True
    >>> f("(()())")
    True
    >>> f(")(()")
    False
    """
    depth = 0
    for b in a:
        if b == "(":
            depth += 1
        else:
            depth -= 1
        if depth < 0:
            return False
    return depth == 0
