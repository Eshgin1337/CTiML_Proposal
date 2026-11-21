def f(a, b):
    """
    As an educational data analyst, you need to develop a system to identify students requiring academic intervention based on their performance records. You have access to a comprehensive dataset where each row represents a student's assessment history, and columns represent individual evaluation points (such as quiz scores, attendance marks, or homework completion status). The number of evaluations may vary for different assessment types. Given this performance dataset and a specific concerning score value, your task is to locate all instances of this concerning score and report their exact positions as (student_index, evaluation_point) coordinates. The coordinates must be ordered first by student index in ascending order, and within each student's records, by evaluation point in descending order. This will help identify patterns in student performance and prioritize intervention efforts. For example, if searching for concerning score 1 in a dataset, the system should return coordinates like [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)], where each tuple represents (student_index, evaluation_point). If the dataset is empty or the concerning score isn't found, return an empty list.
    

    """
    coords = [(i, j) for i in range(len(a)) for j in range(len(a[i])) if a[i][j] == b]
    return sorted(sorted(coords, key=lambda x: x[1], reverse=True), key=lambda x: x[0])
