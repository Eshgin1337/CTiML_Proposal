def f(a, b):
    """
    Given two lists a, and b. The first list has basic algebra operations, and 
    the second list is a list of integers. Use the two given lists to build the algebric 
    expression and return the evaluation of this expression.

    The basic algebra operations:
    Addition ( + ) 
    Subtraction ( - ) 
    Multiplication ( * ) 
    Floor division ( // ) 
    Exponentiation ( ** ) 

    Example:
    a['+', '*', '-']
    array = [2, 3, 4, 5]
    result = 2 + 3 * 4 - 5
    => result = 9

    Note:
        The length of a list is equal to the length of b list minus one.
        b is a list of of non-negative integers.
        a list has at least one operator, and b list has at least two operands.

    """
    expression = str(b[0])
    for oprt, oprn in zip(a, b[1:]):
        expression+= oprt + str(oprn)
    return eval(expression)
