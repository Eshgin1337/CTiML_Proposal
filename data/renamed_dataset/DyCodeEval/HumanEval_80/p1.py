def f(a):
    """
    In a hospital's patient monitoring system, you need to analyze a sequence of medical event codes to identify potentially risky treatment patterns. Given a string of medical event codes where each character represents a distinct medical intervention, determine if the sequence is "safe" by verifying that every three consecutive interventions are different from each other. A sequence is considered safe if it is at least 3 events long and no three consecutive medical events in the sequence are repeated, as recurring patterns may indicate a higher risk of hospital readmission.
    

    """
    if len(a) < 3:
      return False

    for i in range(len(a) - 2):
      
      if a[i] == a[i+1] or a[i+1] == a[i+2] or a[i] == a[i+2]:
        return False
    return True
