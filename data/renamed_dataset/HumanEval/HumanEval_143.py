def f(a):
    """
    You are given a string representing a sentence,
    the sentence contains some words separated by a space,
    and you have to return a string that contains the words from the original sentence,
    whose lengths are prime numbers,
    the order of the words in the new string should be the same as the original one.

    Example 1:
        Input: a = "This is a test"
        Output: "is"

    Example 2:
        Input: a = "lets go for swimming"
        Output: "go for"

    Constraints:
        * 1 <= len(a) <= 100
        * a contains only letters
    """
    new_lst = []
    for word in a.split():
        flg = 0
        if len(word) == 1:
            flg = 1
        for i in range(2, len(word)):
            if len(word)%i == 0:
                flg = 1
        if flg == 0 or len(word) == 2:
            new_lst.append(word)
    return " ".join(new_lst)
