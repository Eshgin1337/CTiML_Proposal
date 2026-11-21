def f(a):
    """
    In a financial institution's investment tracking system, portfolio IDs are assigned sequentially from 1 up to a maximum number a, where palindromic IDs are reserved for special investment categories. Even palindromic IDs are allocated to low-risk investment portfolios, while odd palindromic IDs are designated for high-risk investment portfolios. Given the maximum portfolio ID number a in the system, determine how many low-risk and high-risk special investment categories can be created. Return a tuple containing the count of available low-risk portfolio IDs (even palindromes) and high-risk portfolio IDs (odd palindromes) respectively. The system must work with a maximum portfolio ID between 1 and 1000, inclusive. For example, if the maximum ID is 12, there would be 4 low-risk categories (2, 4, 6, 8) and 6 high-risk categories (1, 3, 5, 7, 9, 11). The returned tuple must list the count of even palindromic IDs first, followed by the count of odd palindromic IDs.
    

    """
    def is_palindrome(n):
        return str(n) == str(n)[::-1]

    even_palindrome_count = 0
    odd_palindrome_count = 0

    for i in range(1, a+1):
        if i%2 == 1 and is_palindrome(i):
                odd_palindrome_count += 1
        elif i%2 == 0 and is_palindrome(i):
            even_palindrome_count += 1
    return (even_palindrome_count, odd_palindrome_count)
