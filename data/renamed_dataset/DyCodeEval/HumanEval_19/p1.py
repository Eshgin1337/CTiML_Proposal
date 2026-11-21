from typing import List

def f(a: str) -> str:
    """
    A parking management system receives a space-separated sequence of written numerals (from 'zero' to 'nine') representing different pricing tiers for parking slots throughout the day. Each written numeral corresponds to a specific pricing level based on demand, where 'zero' represents the lowest rate and 'nine' represents the premium rate. The system needs to organize these pricing tiers in ascending order to display available parking slots from most affordable to most expensive.
    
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
