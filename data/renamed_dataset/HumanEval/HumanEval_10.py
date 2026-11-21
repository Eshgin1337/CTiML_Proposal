def is_palindrome(string: str) -> bool:
    """ Test if given string is a palindrome """
    return string == string[::-1]


def f(a: str) -> str:
    """ Find the shortest palindrome that begins with a supplied string.
    Algorithm idea is simple:
    - Find the longest postfix of supplied string that is a palindrome.
    - Append to the end of the string reverse of a string prefix that comes before the palindromic suffix.
    >>> f('')
    ''
    >>> f('cat')
    'catac'
    >>> f('cata')
    'catac'
    """
    if not a:
        return ''

    beginning_of_suffix = 0

    while not is_palindrome(a[beginning_of_suffix:]):
        beginning_of_suffix += 1

    return a + a[:beginning_of_suffix][::-1]
