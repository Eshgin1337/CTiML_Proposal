from typing import List

def f(a: str) -> str:
    """
    A hospital's patient monitoring system receives risk assessment scores as text indicators ('zero' through 'nine') for each readmission factor, separated by spaces. Each score represents a different clinical risk factor such as vital signs or medication adherence that contributes to potential readmission. The system needs to sort these text-based scores from lowest to highest risk to help clinicians prioritize patient interventions. Create a function that takes these space-separated text scores and returns them in ascending order.
    
    >>>f('three one five')
    'one three five'
    """
    value_map = {
        'zero': 0,
        'one': 1,
        'two': 2,
        'three': 3,
        'four': 4,
        'five': 5,
        'six': 6,
        'seven': 7,
        'eight': 8,
        'nine': 9
    }
    return ' '.join(sorted([x for x in a.split(' ') if x], key=lambda x: value_map[x]))
