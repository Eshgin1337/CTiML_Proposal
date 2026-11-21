def f(a):
    """
    In a bank's fraud detection system, you need to identify potential transaction anomalies by finding the most recent transaction that shows an unexpected decrease in amount compared to its previous transaction. Given a sequence of transaction amounts, create a function that returns the position of the latest transaction where its amount is lower than the preceding transaction amount. If all transactions show a consistently increasing or equal pattern, return -1 to indicate no suspicious patterns were detected. The transaction sequence will contain unique monetary values.
    

    """
    ind=-1
    i=1
    while i<len(a):
      if a[i]<a[i-1]:
        ind=i
      i+=1
    return ind
