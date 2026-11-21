from typing import List

def f(a: str) -> str:
    """
    A bank's fraud detection system receives transaction amounts encoded as text numerals ('zero' through 'nine') representing distinct credit card purchases made within a time window. The system needs to sort these transaction values in ascending order to identify potential fraudulent spending patterns. Given a space-separated string of text numerals representing transaction amounts, create a function that returns the sorted sequence from smallest to largest value.
    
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
