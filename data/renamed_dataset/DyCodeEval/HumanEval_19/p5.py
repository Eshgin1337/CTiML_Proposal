from typing import List

def f(a: str) -> str:
    """
    The hospital's emergency room tracking system records hourly patient arrivals using written-out numbers from 'zero' to 'nine' (e.g., "five three one" for different hours). The system needs to sort these hourly patient counts from lowest to highest to identify patterns and optimize staff scheduling. Create a function that takes a space-separated string of written numbers representing hourly patient arrivals and returns the same numbers sorted in ascending order.
    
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
