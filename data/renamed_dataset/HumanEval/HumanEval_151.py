def f(a):
    '''
    Given a list of numbers, return the sum of squares of the numbers
    in the list that are odd. Ignore numbers that are negative or not integers.
    
    f([1, 3, 2, 0]) == 1 + 9 + 0 + 0 = 10
    f([-1, -2, 0]) == 0
    f([9, -2]) == 81
    f([0]) == 0  
   
    If the input list is empty, return 0.
    '''
    return sum([i**2 for i in a if i > 0 and i%2!=0 and "." not in str(i)])
