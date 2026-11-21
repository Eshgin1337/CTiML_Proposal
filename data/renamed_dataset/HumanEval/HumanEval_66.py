def f(a):
    """Task
    Write a function that takes a string as input and returns the sum of the upper characters only'
    ASCII codes.

    Examples:
        f("") => 0
        f("abAB") => 131
        f("abcCd") => 67
        f("helloE") => 69
        f("woArBld") => 131
        f("aAaaaXa") => 153
    """
    if a == "": return 0
    return sum(ord(char) if char.isupper() else 0 for char in a)
