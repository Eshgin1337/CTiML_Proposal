from typing import List

def f(a: str) -> List[int]:
    """
    In a digital music education platform, students are given rhythm exercises encoded in a simplified notation system to assess their understanding of musical timing. The system uses 'o' to represent a whole note (4 counts), 'o|' for a half note (2 counts), and '.|' for a quarter note (1 count) in the exercise sequences. Create a function that analyzes a student's assigned rhythm pattern and converts it into an array of beat counts, helping the learning system evaluate their comprehension of note durations. The function should process the input string of musical symbols and output an array where each number represents the duration of the corresponding note in beats.
    
    >>>f('o o| .| o| o| .| .| .| .| o o')
    [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]
    """
    note_map = {'o': 4, 'o|': 2, '.|': 1}
    return [note_map[x] for x in a.split(' ') if x]
