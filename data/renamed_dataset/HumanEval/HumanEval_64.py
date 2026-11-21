FIX = """
Add more test cases.
"""

def f(a):
    """Write a function f which takes a string representing
    a word as input and returns the number of vowels in the string.
    Vowels in this case are 'a', 'e', 'i', 'o', 'u'. Here, 'y' is also a
    vowel, but only when it is at the end of the given word.

    Example:
    >>> f("abcde")
    2
    >>> f("ACEDY")
    3
    """
    vowels = "aeiouAEIOU"
    n_vowels = sum(c in vowels for c in a)
    if a[-1] == 'y' or a[-1] == 'Y':
        n_vowels += 1
    return n_vowels
