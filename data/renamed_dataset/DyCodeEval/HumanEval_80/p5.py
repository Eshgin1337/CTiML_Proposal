def f(a):
    """
    You are tasked with developing a fraud detection system that analyzes sequences of banking transactions. Given a sequence of transaction codes where each code represents a specific banking operation (withdrawal, deposit, or transfer), determine if the sequence follows a safe pattern. A transaction sequence is considered safe if it contains at least 3 transactions and any 3 consecutive transactions are of different types, as identical consecutive operations may indicate potential fraud.
    

    """
    if len(a) < 3:
      return False

    for i in range(len(a) - 2):
      
      if a[i] == a[i+1] or a[i+1] == a[i+2] or a[i] == a[i+2]:
        return False
    return True
