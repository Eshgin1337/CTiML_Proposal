def f(a):
    """
    A bank's fraud detection system monitors credit card transactions across different geographical locations, each uniquely identified by a location code. Given a sequence of transaction location codes recorded over a specific timeframe, your task is to determine if these transactions could represent a legitimate travel pattern. The system needs to verify if the sequence of locations could form a physically feasible route by considering different possible starting points in the customer's journey. To analyze this, you can shift the entire sequence of location codes to the right, where each shift moves all locations one position to the right, with the last location wrapping around to the beginning. This shift operation can be performed multiple times to check different potential starting points of the journey. A feasible travel pattern would show locations in a non-decreasing sequential order after some number of shifts, indicating gradual movement across regions rather than suspicious jumps between distant locations. Your task is to determine if it's possible to achieve a non-decreasing sequence of location codes through any number of such shifts, which would suggest a plausible travel pattern. If achieving such an order is possible, the transaction sequence should be considered potentially legitimate; if impossible, it should be flagged as suspicious. Each location code in the sequence is guaranteed to be unique, as the same exact location would not be visited twice in the analyzed timeframe. If no transactions are recorded in the sequence, the pattern should be considered valid by default.
    

    """
    if len(a)==0:
      return True
    sorted_array=sorted(a)
    my_arr=[]
    
    min_value=min(a)
    min_index=a.index(min_value)
    my_arr=a[min_index:]+a[0:min_index]
    for i in range(len(a)):
      if my_arr[i]!=sorted_array[i]:
        return False
    return True
