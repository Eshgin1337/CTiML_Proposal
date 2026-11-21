def f(a):
    '''
    Create a function that returns True if the last character
    of a given string is an alphabetical character and is not
    a part of a word, and False otherwise.
    Note: "word" is a group of characters separated by space.

    Examples:
    f("apple pie") ➞ False
    f("apple pi e") ➞ True
    f("apple pi e ") ➞ False
    f("") ➞ False 
    '''
 
    check = a.split(' ')[-1]
    return True if len(check) == 1 and (97 <= ord(check.lower()) <= 122) else False
