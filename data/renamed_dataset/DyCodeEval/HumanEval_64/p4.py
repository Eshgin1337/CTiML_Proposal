FIX = '\nAdd more test cases.\n'

def f(a):
    """
    Design a function for a public transit announcement system that analyzes bus route names and stop identifiers to optimize automated voice announcements. The function should count the number of pronunciation points (vowels) in a given route or stop name, where the standard vowels 'a', 'e', 'i', 'o', 'u' are always counted, and 'y' is counted only when it appears at the end of the name. This analysis will help determine proper syllable emphasis and speech timing for clear transit announcements, ensuring passengers can easily understand automated stop notifications. The function must return the total number of pronunciation points to help calibrate the text-to-speech system's rhythm and pacing.
    
    >>>f("abcde")
    2
    >>>f("ACEDY")
    3
    """
    vowels = "aeiouAEIOU"
    n_vowels = sum(c in vowels for c in a)
    if a[-1] == 'y' or a[-1] == 'Y':
        n_vowels += 1
    return n_vowels
