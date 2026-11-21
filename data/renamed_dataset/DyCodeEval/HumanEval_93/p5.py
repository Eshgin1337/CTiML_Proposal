def f(a):
    """
    Design a privacy-preserving function for a professional networking platform that encodes users' career descriptions before sharing them within local networks. The function must transform the text by inverting the case of all alphabetic characters and substituting each vowel with the letter that comes two positions after it in the alphabet. The encoding should be applied to career-related text containing only letters, allowing professionals to share their expertise within their local radius while maintaining a basic level of privacy.
    
    >>>f('test')
    'TGST'
    >>>f('This is a message')
    'tHKS KS C MGSSCGG'
    """
    vowels = "aeiouAEIOU"
    vowels_replace = dict([(i, chr(ord(i) + 2)) for i in vowels])
    a = a.swapcase()
    return ''.join([vowels_replace[i] if i in vowels else i for i in a])
