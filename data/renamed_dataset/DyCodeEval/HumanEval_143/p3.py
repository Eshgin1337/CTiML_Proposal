def f(a):
    """
    In an adaptive learning system analyzing student responses, you need to identify and extract words of prime-number lengths from a student's written answer to help assess their vocabulary complexity level. Given a student's response text, return a new string containing only those words whose character counts are prime numbers, maintaining their original sequence in the response.
    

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
