def f(a):
    """
    As part of a credit scoring system, analyze a customer's transaction history identifier to determine the distribution of even and odd digits within it. The system needs to return two values: the count of even digits and the count of odd digits found in the identifier. This pattern analysis helps assess transaction behavior patterns, where the distribution of even and odd digits serves as one of the factors in the automated credit assessment process.
    

    """
    even_count = 0
    odd_count = 0
    for i in str(abs(a)):
        if int(i)%2==0:
            even_count +=1
        else:
            odd_count +=1
    return (even_count, odd_count)
