def f(a):
    """
    In a bank's transaction monitoring system, develop a function that identifies potential suspicious activity by finding the most recent transaction that shows an unusual decrease compared to its preceding transaction amount. Given a sequence of transaction amounts, return the position of the latest transaction that is lower than its immediate previous transaction. If all transactions show a consistently increasing or equal pattern, return -1 to indicate no suspicious patterns were detected. The transaction sequence will contain unique monetary values.
    

    """
    ind=-1
    i=1
    while i<len(a):
      if a[i]<a[i-1]:
        ind=i
      i+=1
    return ind
