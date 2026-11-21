def f(a):
    """
    Given an array a of integers, find the minimum number of elements that
    need to be changed to make the array palindromic. A palindromic array is an array that
    is read the same backwards and forwards. In one change, you can change one element to any other element.

    For example:
    f([1,2,3,5,4,7,9,6]) == 4
    f([1, 2, 3, 4, 3, 2, 2]) == 1
    f([1, 2, 3, 2, 1]) == 0
    """
    ans = 0
    for i in range(len(a) // 2):
        if a[i] != a[len(a) - i - 1]:
            ans += 1
    return ans
