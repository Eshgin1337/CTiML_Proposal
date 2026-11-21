def f(a):
    """
    In an automated essay grading system, you need to analyze a student's written submission by identifying all words whose character lengths are prime numbers, maintaining their original sequence in the text. Given a sentence from a student's essay containing only letters and spaces, create a new sentence containing only those words whose lengths are prime numbers, preserving their original order.
    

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
