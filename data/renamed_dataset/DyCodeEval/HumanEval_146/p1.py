def f(a):
    """
    Design a fraud detection function that identifies suspicious banking transactions by analyzing transaction amounts across multiple channels. A transaction is flagged as suspicious when the amount exceeds $10 and both the first and last digits of the amount (ignoring the negative sign for withdrawals) are odd numbers (1,3,5,7,9). Return the total count of suspicious transactions from the given sequence of transaction amounts.
    

    """
    
    count = 0
    for num in a:
        if num > 10:
            odd_digits = (1, 3, 5, 7, 9)
            number_as_string = str(num)
            if int(number_as_string[0]) in odd_digits and int(number_as_string[-1]) in odd_digits:
                count += 1
        
    return count 
