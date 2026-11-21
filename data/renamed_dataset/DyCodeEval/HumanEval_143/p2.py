def f(a):
    """
    In a social networking platform's status update analysis system, given a user's post content, identify and extract only those words whose character lengths are prime numbers, maintaining their original sequence, as these words serve as key interest indicators for the friend recommendation algorithm. The post content will only contain alphabetic characters and spaces, with a maximum length of 100 characters.
    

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
