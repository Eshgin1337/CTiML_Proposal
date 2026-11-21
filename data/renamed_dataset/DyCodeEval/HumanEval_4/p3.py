from typing import List

def f(a: List[float]) -> float:
    """
    Calculate the average extent to which individual student performance metrics deviate from the class mean to identify at-risk students who may need intervention. Given a series of student attendance or grade scores, determine how far each student typically strays from the class average by computing the Mean Absolute Deviation, which will help identify students showing concerning patterns of inconsistency or decline.
    
    >>>f([1.0, 2.0, 3.0, 4.0])
    1.0
    """
    mean = sum(a) / len(a)
    return sum(abs(x - mean) for x in a) / len(a)
