def f(a):
    """
    Design a function for a social media platform that analyzes a user's post and calculates an interest score based on the ASCII values of emphasized keywords (marked by uppercase letters) to improve friend recommendations. The function should process a string containing mixed-case text and return the sum of ASCII values for uppercase characters only, which will be used as part of the recommendation algorithm's matching score.
    

    """
    if a == "": return 0
    return sum(ord(char) if char.isupper() else 0 for char in a)
