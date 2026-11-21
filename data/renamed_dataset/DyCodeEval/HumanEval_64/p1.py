FIX = '\nAdd more test cases.\n'

def f(a):
    """
    Design a function for a delivery fleet's voice navigation system that analyzes street names to improve pronunciation accuracy. The function should count all standard vowels ('a', 'e', 'i', 'o', 'u') in a street name, and also count 'y' as a vowel only when it appears at the end of the street name. This phonetic analysis helps drivers receive clearer voice navigation commands and reduces delivery errors due to misheard street names. The system should process any street name input and return the total number of qualifying vowels to calibrate the text-to-speech engine's pronunciation patterns.
    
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
