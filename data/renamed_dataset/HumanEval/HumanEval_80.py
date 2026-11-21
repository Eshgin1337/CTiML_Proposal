def f(a):
    """You are given a string a.
    Your task is to check if the string is happy or not.
    A string is happy if its length is at least 3 and every 3 consecutive letters are distinct
    For example:
    f(a) => False
    f(aa) => False
    f(abcd) => True
    f(aabb) => False
    f(adb) => True
    f(xyy) => False
    """
    if len(a) < 3:
      return False

    for i in range(len(a) - 2):
      
      if a[i] == a[i+1] or a[i+1] == a[i+2] or a[i] == a[i+2]:
        return False
    return True
