def f(a, b, c):
    """
    As part of an adaptive geometry learning module, you need to create a function that helps students verify their understanding of right triangles. The function should analyze three side lengths that a student inputs during their practice session and determine if they form a right triangle. Given three positive numbers representing the sides of a triangle in the learning exercise, return True if these measurements form a right triangle, and False if they do not. This verification tool will help students self-check their work while learning the Pythagorean theorem and build confidence in identifying right triangles through hands-on practice.
    

    """
    return a*a == b*b + c*c or b*b == a*a + c*c or c*c == a*a + b*b
