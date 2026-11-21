from typing import List

def f(a: str) -> List[int]:
    """
    In a digital music education platform, students learn rhythm patterns using a simplified notation system where 'o' represents a whole note (4 counts), 'o|' represents a half note (2 counts), and '.|' represents a quarter note (1 count). Create a function that analyzes a student's rhythm exercise input string containing these symbols and converts it into a sequence of beat counts. The function should process the input string from left to right, identifying each note symbol, and output an array of integers where each number represents the duration of the corresponding note in beats. This tool will help students visualize and understand the timing relationships between different note values in their rhythm exercises.
    
    >>>f('o o| .| o| o| .| .| .| .| o o')
    [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]
    """
    note_map = {'o': 4, 'o|': 2, '.|': 1}
    return [note_map[x] for x in a.split(' ') if x]
