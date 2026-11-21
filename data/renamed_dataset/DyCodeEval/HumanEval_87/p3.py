def f(a, b):
    """
    In a multi-branch banking system, you need to develop a risk monitoring system that identifies specific risk scores across different branch offices' loan assessment data. Each branch office maintains its own set of credit risk assessments, with varying depths of evaluation criteria depending on available customer information. Given a collection of branch office data where each branch has multiple risk assessment scores, and a critical risk threshold value, identify all locations where this threshold appears in the data. Return a list of coordinate pairs (branch_index, criteria_index) indicating where the risk threshold was found, with branch_index and criteria_index starting from 0. The coordinates should be sorted first by branch index in ascending order, and within each branch, by criteria index in descending order. This will help loan officers quickly identify and prioritize high-risk applications across all branches. The system should handle cases where some branches may have no assessment data or varying numbers of assessment criteria, and return an empty list if no matches are found or if the input data is empty.
    

    """
    coords = [(i, j) for i in range(len(a)) for j in range(len(a[i])) if a[i][j] == b]
    return sorted(sorted(coords, key=lambda x: x[1], reverse=True), key=lambda x: x[0])
