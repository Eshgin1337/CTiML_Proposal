def f(a, b):
    """
    As an educational data analyst, you need to develop a student performance prediction system that combines different academic metrics using a weighted formula. You are given two lists: a weightFormula list containing mathematical operations ('+', '*', '-', '//', '**') that define how to combine the metrics, and a performanceMetrics list containing non-negative integer values representing student's attendance percentage, homework completion rates, and quiz scores. The weightFormula list specifies how consecutive metrics should be combined (for example: first metric '+' second metric '*' third metric '-' fourth metric), while the performanceMetrics list contains the actual values to be computed. The length of weightFormula is always one less than performanceMetrics, and weightFormula must contain at least one operation while performanceMetrics must contain at least two values. Your task is to build and evaluate this formula to generate a single numerical score that predicts the student's overall performance. The resulting score will help identify students who may need early intervention based on their current academic standing.
    

    """
    expression = str(b[0])
    for oprt, oprn in zip(a, b[1:]):
        expression+= oprt + str(oprn)
    return eval(expression)
