def f(a):
    """
    Given a sequence of transaction risk scores, create a prioritized fraud review list by sorting valid risk levels (1-9), arranging them from highest to lowest priority, and converting each risk level to its written form ("One" through "Nine") for report readability. Any risk scores outside the valid range of 1-9 should be excluded from the final review list, as they represent corrupted risk assessment data.
    

    """
    dic = {
        1: "One",
        2: "Two",
        3: "Three",
        4: "Four",
        5: "Five",
        6: "Six",
        7: "Seven",
        8: "Eight",
        9: "Nine",
    }
    sorted_arr = sorted(a, reverse=True)
    new_arr = []
    for var in sorted_arr:
        try:
            new_arr.append(dic[var])
        except:
            pass
    return new_arr
