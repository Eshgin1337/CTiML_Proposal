def f(a, b):
    """
    In a hospital's patient monitoring system, you need to analyze historical patient data to identify potential readmission risks. You are given a collection of patient records where each record contains varying numbers of vital sign measurements and risk factors. Each patient's data is represented as a row, and the measurements within each row represent different health indicators, with some patients having more measurements than others. Given this dataset and a critical threshold value, your task is to locate all occurrences of this threshold value across all patient records. Return a list of coordinate pairs (patient_index, measurement_index) indicating where this critical value appears, where indices start from 0. The coordinates should be sorted first by patient index in ascending order, and within the same patient record, by measurement index in descending order. This will help healthcare providers quickly identify patterns of concerning measurements across multiple patients. For empty records or when no matches are found, return an empty list. The system will use these coordinates to generate alerts for patients who may require additional monitoring based on their historical data patterns.
    

    """
    coords = [(i, j) for i in range(len(a)) for j in range(len(a[i])) if a[i][j] == b]
    return sorted(sorted(coords, key=lambda x: x[1], reverse=True), key=lambda x: x[0])
