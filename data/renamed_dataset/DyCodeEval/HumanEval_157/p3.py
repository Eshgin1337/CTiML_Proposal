def f(a, b, c):
    """
    As part of an automated geometry assignment grading system, develop a function that evaluates whether student-provided triangle measurements represent a valid right triangle. Given three side lengths from a student's solution, determine if they form a right triangle where one of the angles is exactly 90 degrees. The function should analyze the three side lengths using the Pythagorean theorem to verify if the triangle satisfies the condition where the square of the longest side equals the sum of squares of the other two sides. The system needs to return True if the measurements form a right triangle, and False if they do not, helping teachers quickly assess student understanding of right triangle properties.
    

    """
    return a*a == b*b + c*c or b*b == a*a + c*c or c*c == a*a + b*b
