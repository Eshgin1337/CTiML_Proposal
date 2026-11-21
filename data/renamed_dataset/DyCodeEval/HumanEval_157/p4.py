def f(a, b, c):
    """
    As part of a personalized geometry learning module, students are asked to measure and verify right triangles using their own measurements. Given three measurements taken by a student during their hands-on geometry exercise, determine if they have correctly identified a right triangle. Write a function that takes these three measurements and returns True if they form a right triangle, and False otherwise. A right triangle is defined by having one 90-degree angle, which can be verified using the Pythagorean theorem where the square of the longest side equals the sum of squares of the other two sides.
    

    """
    return a*a == b*b + c*c or b*b == a*a + c*c or c*c == a*a + b*b
