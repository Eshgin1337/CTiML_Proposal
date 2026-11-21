def f(a, b):
    """
    In a personalized learning system, students receive performance scores after completing educational modules, with the last digit representing their proficiency level from 0-9. To pair students for collaborative learning activities, the system needs to calculate a compatibility score based on their individual proficiency levels. Create a function that takes two students' performance scores and returns the product of their proficiency levels (unit digits). This compatibility score helps determine how well-matched the students are for peer learning activities. The function should work with both positive and negative performance scores (where negative indicates areas needing improvement), and always consider only the unit digit of each score. For example, if one student scores 148 (proficiency level 8) and another scores 412 (proficiency level 2), their compatibility score would be 16, indicating a moderate match for peer learning.
    

    """
    return abs(a % 10) * abs(b % 10)
