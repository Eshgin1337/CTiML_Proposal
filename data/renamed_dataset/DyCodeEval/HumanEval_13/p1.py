def f(a: int, b: int) -> int:
    """
    Find the largest number of equal-sized study groups that can be formed when organizing both a total of a learning modules and b students, ensuring each group gets the same number of modules to work on and contains the same number of students.
    
    >>>f(3, 5)
    1
    >>>f(25, 15)
    5
    """
    while b:
        a, b = b, a % b
    return a
