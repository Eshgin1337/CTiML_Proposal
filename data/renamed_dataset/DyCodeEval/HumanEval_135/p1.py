def f(a):
    """
    In a social networking platform's friend recommendation system, you need to identify where the current ranking algorithm may need adjustment. Given an array of interaction scores for potential friend recommendations, find the position of the first recommendation that has a lower interaction score than the recommendation immediately before it in the ranking. This position indicates where the recommendation order becomes suboptimal based on user engagement patterns. If all recommendations are perfectly ordered (increasing interaction scores), return -1. The interaction scores for each potential friend recommendation are unique.
    

    """
    ind=-1
    i=1
    while i<len(a):
      if a[i]<a[i-1]:
        ind=i
      i+=1
    return ind
