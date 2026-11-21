def f(a):
    """
    Design a credit report encoding function for the bank's secure data transmission system that processes confidential customer financial records. The function must transform sensitive credit data by converting lowercase letters to uppercase (and vice versa) while replacing all vowels with letters positioned two places after them in the alphabet to maintain regulatory compliance standards. The encoding should only process alphabetic characters in the credit report, preserving the original data structure while ensuring secure transmission between internal banking systems.
    
    >>>f('test')
    'TGST'
    >>>f('This is a message')
    'tHKS KS C MGSSCGG'
    """
    vowels = "aeiouAEIOU"
    vowels_replace = dict([(i, chr(ord(i) + 2)) for i in vowels])
    a = a.swapcase()
    return ''.join([vowels_replace[i] if i in vowels else i for i in a])
