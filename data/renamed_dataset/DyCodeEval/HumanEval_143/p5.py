def f(a):
    """
    In an automated writing assessment system, given a student's written response, identify all words whose character lengths are prime numbers, maintaining their original sequence in the text. The system must process submissions containing only alphabetic characters and spaces, with total response lengths between 1 and 100 characters, to help evaluate vocabulary complexity patterns in student writing.
    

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
