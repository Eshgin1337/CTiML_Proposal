def f(a):
    """
    You are given a positive integer a. You have to create an integer array a of length a.
        For each i (1 ≤ i ≤ a), the value of a[i] = i * i - i + 1.
        Return the number of triples (a[i], a[j], a[k]) of a where i < j < k, 
    and a[i] + a[j] + a[k] is a multiple of 3.

    Example :
        Input: a = 5
        Output: 1
        Explanation: 
        a = [1, 3, 7, 13, 21]
        The only valid triple is (1, 7, 13).
    """
    A = [i*i - i + 1 for i in range(1,a+1)]
    ans = []
    for i in range(a):
        for j in range(i+1,a):
            for k in range(j+1,a):
                if (A[i]+A[j]+A[k])%3 == 0:
                    ans += [(A[i],A[j],A[k])]
    return len(ans)
