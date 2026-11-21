def f(a):
    """You are given a word. Your task is to find the closest vowel that stands between 
    two consonants from the right side of the word (case sensitive).
    
    Vowels in the beginning and ending doesn't count. Return empty string if you didn't
    find any vowel met the above condition. 

    You may assume that the given string contains English letter only.

    Example:
    f("yogurt") ==> "u"
    f("FULL") ==> "U"
    f("quick") ==> ""
    f("ab") ==> ""
    """
    if len(a) < 3:
        return ""

    vowels = {"a", "e", "i", "o", "u", "A", "E", 'O', 'U', 'I'}
    for i in range(len(a)-2, 0, -1):
        if a[i] in vowels:
            if (a[i+1] not in vowels) and (a[i-1] not in vowels):
                return a[i]
    return ""
