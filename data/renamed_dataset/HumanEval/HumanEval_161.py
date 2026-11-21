def f(a):
    """You are given a string a.
    if a[i] is a letter, reverse its case from lower to upper or vise versa, 
    otherwise keep it as it is.
    If the string contains no letters, reverse the string.
    The function should return the resulted string.
    Examples
    f("1234") = "4321"
    f("ab") = "AB"
    f("#a@C") = "#A@c"
    """
    flg = 0
    idx = 0
    new_str = list(a)
    for i in a:
        if i.isalpha():
            new_str[idx] = i.swapcase()
            flg = 1
        idx += 1
    a = ""
    for i in new_str:
        a += i
    if flg == 0:
        return a[len(a)::-1]
    return a
