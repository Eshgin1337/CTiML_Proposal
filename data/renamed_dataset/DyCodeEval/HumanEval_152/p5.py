def f(a, b):
    """
    In a personalized learning environment, students are encouraged to reflect on their academic performance through self-assessment. Before receiving their actual scores, students predict their expected performance for each completed learning module. To evaluate the accuracy of students' self-assessment abilities, we need to compare their predicted scores with their actual performance metrics across multiple learning modules. For each learning module, if the student's prediction matches their actual score, they receive a self-awareness rating of 0, indicating perfect self-assessment. When predictions differ from actual scores, the self-awareness rating equals the absolute difference between the predicted and actual scores. Given two sequences of equal length - one containing the actual scores and another containing the student's predictions - create a self-awareness profile that shows how accurately the student assessed their performance in each module. Each score and prediction is represented as a numerical value, and the resulting profile should maintain the same sequential order as the original modules.
    

    """
    return [abs(x-y) for x,y in zip(a,b)]
