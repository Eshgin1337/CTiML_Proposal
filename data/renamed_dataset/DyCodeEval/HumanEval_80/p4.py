def f(a):
    """
    As a social media platform's security analyst, you need to determine if a user's interaction pattern is authentic based on their interaction sequence. An interaction pattern is considered authentic if it is at least 3 interactions long and any sequence of 3 consecutive interactions contains distinct types of engagement (commenting, sharing, messaging, etc.). Your task is to develop a system that identifies whether a given interaction sequence follows this authenticity rule. Each interaction type is represented by a single character in the sequence.
    

    """
    if len(a) < 3:
      return False

    for i in range(len(a) - 2):
      
      if a[i] == a[i+1] or a[i+1] == a[i+2] or a[i] == a[i+2]:
        return False
    return True
