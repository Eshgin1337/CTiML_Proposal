def f(a, b):
    """
    Given a minimum required attendance (a) and maximum venue capacity (b) for a social event, develop a function that determines the largest even number of attendees that can be accommodated while staying within these bounds. The function should help event organizers optimize group sizes for activities that require even-numbered participants (like partner dancing or team sports), and return -1 if no valid even-numbered arrangement is possible. The attendance numbers must fall within the inclusive range between the minimum requirement and maximum capacity.
    

    """
    if a > b:
        return -1
    if b % 2 == 0:
        return b
    if a == b:
        return -1
    return b - 1
