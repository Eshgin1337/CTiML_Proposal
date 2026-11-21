def anti_shuffle(s):
    """Given a non-empty list of integers lst. add the even elements that are at odd indices..


    Examples:
        add([4, 2, 6, 7]) ==> 2 
    """
    return ' '.join([''.join(sorted(list(i))) for i in s.split(' ')])
