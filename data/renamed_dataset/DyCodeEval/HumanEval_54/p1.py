def f(a: str, b: str):
    """
    Design a function for an adaptive learning system that determines if a student's submitted answer contains exactly the same letters as the correct answer stored in the system, regardless of letter arrangement. The function should help the system evaluate spelling exercises where letter order doesn't matter, such as word scramble activities.
    
    >>>f('eabcdzzzz', 'dddzzzzzzzddeddabc')
    True
    >>>f('abcd', 'dddddddabc')
    True
    >>>f('dddddddabc', 'abcd')
    True
    >>>f('eabcd', 'dddddddabc')
    False
    >>>f('abcd', 'dddddddabce')
    False
    >>>f('eabcdzzzz', 'dddzzzzzzzddddabc')
    False
    """
    return set(a) == set(b)
