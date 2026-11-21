def f(a):
    """
    Design a fraud detection function that identifies potential suspicious activity by finding the most recent transaction that breaks a customer's typical spending progression. Given a sequence of transaction amounts, return the position of the latest transaction that is lower than the previous transaction, as this could indicate unauthorized use or suspicious behavior. If all transactions follow an increasing or stable pattern, return -1 to indicate no suspicious activity. The transaction amounts in the sequence will all be unique.
    

    """
    ind=-1
    i=1
    while i<len(a):
      if a[i]<a[i-1]:
        ind=i
      i+=1
    return ind
