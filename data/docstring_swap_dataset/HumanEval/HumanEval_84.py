def solve(N):
    """
    Given a positive integer n, return the count of the numbers of n-digit
    positive integers that start or end with 1.
    """
    return bin(sum(int(i) for i in str(N)))[2:]
