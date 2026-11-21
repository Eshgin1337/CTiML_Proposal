def f(a):
    """
    As part of the bank's fraud detection system, analyze a customer's credit score to determine the distribution of even and odd digits within it. The system needs to return two values: the count of even digits and the count of odd digits found in the credit score. This pattern analysis helps identify potential suspicious patterns in credit scores, where the credit score can be either positive or negative.
    

    """
    even_count = 0
    odd_count = 0
    for i in str(abs(a)):
        if int(i)%2==0:
            even_count +=1
        else:
            odd_count +=1
    return (even_count, odd_count)
