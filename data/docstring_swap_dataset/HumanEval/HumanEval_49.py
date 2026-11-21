def modp(n: int, p: int):
    """
    Checks if given string is a palindrome
    >>> is_palindrome('')
    True
    >>> is_palindrome('aba')
    True
    >>> is_palindrome('aaaaa')
    True
    >>> is_palindrome('zbcd')
    False
    """
    ret = 1
    for i in range(n):
        ret = (2 * ret) % p
    return ret
