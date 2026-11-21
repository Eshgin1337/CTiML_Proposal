def f(a, b, c):
    """
    As part of an adaptive learning assessment, students are presented with three numerical values representing the side lengths of a potential triangle. Your task is to develop a function that determines whether these measurements could form a valid triangle and calculates its area if valid. A triangle is considered valid only when the sum of any two sides exceeds the length of the remaining side. For valid triangles, calculate and return the area rounded to two decimal places; for invalid combinations, return -1 to indicate an impossible triangle formation. This assessment helps evaluate students' understanding of both triangle inequality theorem and area calculation concepts, adapting subsequent problems based on their performance.
    

    """
    if a + b <= c or a + c <= b or b + c <= a:
        return -1 
    s = (a + b + c)/2    
    area = (s * (s - a) * (s - b) * (s - c)) ** 0.5
    area = round(area, 2)
    return area
