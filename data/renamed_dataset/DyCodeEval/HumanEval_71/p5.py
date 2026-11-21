def f(a, b, c):
    """
    As part of an automated geometry assessment system, develop a function that evaluates student-submitted triangle measurements to provide instant feedback. The function should take three side lengths of a proposed triangle and determine if they constitute a valid triangle shape according to the geometric principle that the sum of any two sides must exceed the third side. If the measurements form a valid triangle, calculate and return its area rounded to two decimal places using Heron's formula. However, if the submitted measurements violate the triangle inequality theorem, return -1 to indicate an invalid triangle configuration, helping students understand their error. This validation tool will be used to check homework submissions where students are asked to measure and analyze triangular shapes in their environment.
    

    """
    if a + b <= c or a + c <= b or b + c <= a:
        return -1 
    s = (a + b + c)/2    
    area = (s * (s - a) * (s - b) * (s - c)) ** 0.5
    area = round(area, 2)
    return area
