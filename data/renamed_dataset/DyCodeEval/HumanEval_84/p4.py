def f(a):
    """
    In a social media platform's content recommendation system, you need to process user engagement metrics for posts. Given a post's total interaction count a (sum of likes, shares, and comments), calculate the sum of its individual digits and convert this sum to its binary representation. This binary value will be used as part of the platform's recommendation algorithm to determine content visibility. The interaction count a cannot exceed 10000 to maintain system performance. For example, if a post receives 1000 total interactions, the sum of digits (1+0+0+0=1) would be represented as "1" in binary, while 150 interactions would result in "110" (1+5+0=6). Return the final binary representation as a string.
    

    """
    return bin(sum(int(i) for i in str(a)))[2:]
