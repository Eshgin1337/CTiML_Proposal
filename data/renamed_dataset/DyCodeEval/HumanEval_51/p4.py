def f(a):
    """
    Design a function for an automated writing assessment system that processes student text submissions by removing all vowels from the input text, helping students understand consonant patterns in their writing. The function should accept any written text submission and return the same text with all vowels (a, e, i, o, u - both lowercase and uppercase) removed while preserving all other characters including spaces, punctuation, and special characters.
    
    >>>f('')
    ''
    >>>f('abcdef')
    'bcdf'
    >>>f('aaaaa')
    ''
    >>>f('aaBAA')
    'B'
    >>>f('zbcd')
    'zbcd'
    """
    return "".join([s for s in a if s.lower() not in ["a", "e", "i", "o", "u"]])
