def f(a):
    """
    Given a string a, count the number of uppercase vowels in even indices.
    
    For example:
    f('aBCdEf') returns 1
    f('abcdefg') returns 0
    f('dBBE') returns 0
    """
    count = 0
    for i in range(0,len(a),2):
        if a[i] in "AEIOU":
            count += 1
    return count
