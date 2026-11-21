def f(a):
    """
    In a dynamic ride-sharing system, write a function that analyzes passenger ride scores and identifies the number of optimal ride-share matches. A ride score is considered optimal when it exceeds 10 points and both its first and last digits are odd numbers, indicating ideal conditions for reducing urban congestion. Given an array of ride scores, return the count of optimal matches.
    

    """
    
    count = 0
    for num in a:
        if num > 10:
            odd_digits = (1, 3, 5, 7, 9)
            number_as_string = str(num)
            if int(number_as_string[0]) in odd_digits and int(number_as_string[-1]) in odd_digits:
                count += 1
        
    return count 
