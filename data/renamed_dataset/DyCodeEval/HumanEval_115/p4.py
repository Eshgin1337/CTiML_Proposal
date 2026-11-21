import math

def f(a, b):
    """
    A hospital is implementing a post-discharge monitoring system to manage patient readmission risks. Each row in the patient monitoring matrix represents an individual patient's timeline, where each marked event (1) indicates a significant risk factor requiring follow-up care. The hospital's care coordination team can address multiple risk factors per follow-up session, with a fixed capacity limit per session. Given the patient monitoring matrix and the number of risk factors that can be addressed in each follow-up session, determine the minimum number of follow-up sessions required to address all identified risk factors across all patients. Each follow-up session can focus on different patients, but the team can only handle up to the specified capacity of risk factors per session. The monitoring matrix will have consistent timeline lengths across all patients, with each position being either a risk factor (1) or no risk factor (0). The number of patients in the monitoring system will not exceed 100, and the length of each patient's timeline will not exceed 100 time units. The team's capacity to handle risk factors in a single session will be between 1 and 10 factors.
    

    """
    return sum([math.ceil(sum(arr)/b) for arr in a])
