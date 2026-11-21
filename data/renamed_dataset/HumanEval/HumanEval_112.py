def f(a,b):
    """Task
    We are given two strings a and b, you have to deleted all the characters in a that are equal to any character in b
    then check if the result string is palindrome.
    A string is called palindrome if it reads the same backward as forward.
    You should return a tuple containing the result string and True/False for the check.
    Example
    For a = "abcde", b = "ae", the result should be ('bcd',False)
    For a = "abcdef", b = "b"  the result should be ('acdef',False)
    For a = "abcdedcba", b = "ab", the result should be ('cdedc',True)
    """
    a = ''.join([char for char in a if char not in b])
    return (a,a[::-1] == a)
