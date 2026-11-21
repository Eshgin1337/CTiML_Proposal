def f(a, b, c):
    """
    As part of an adaptive geometry learning module, you need to create a function that helps students verify their understanding of right triangles. The function should analyze three side lengths from a student's interactive triangle construction exercise and determine if they form a right triangle. The system will use this validation to provide immediate feedback and adjust the difficulty of subsequent problems based on the student's grasp of the Pythagorean theorem. Write a function that accepts three positive numbers representing the sides of a triangle and returns True if they form a right triangle, or False otherwise.
    

    """
    return a*a == b*b + c*c or b*b == a*a + c*c or c*c == a*a + b*b
