def f(a):
    """Given a positive integer a, return the total sum of its digits in binary.
    
    Example
        For a = 1000, the sum of digits will be 1 the output should be "1".
        For a = 150, the sum of digits will be 6 the output should be "110".
        For a = 147, the sum of digits will be 12 the output should be "1100".
    
    Variables:
        @a integer
             Constraints: 0 ≤ a ≤ 10000.
    Output:
         a string of binary number
    """
    return bin(sum(int(i) for i in str(a)))[2:]
