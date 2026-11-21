from typing import List

def f(a: str) -> List[int]:
    """
    In a digital music education platform, students learn rhythm patterns using a simplified notation system where each note is represented by special characters. The system needs to analyze student input where 'o' represents a whole note (4 counts), 'o|' represents a half note (2 counts), and '.|' represents a quarter note (1 count). Given a student's rhythm sequence in this format, create a function that converts the sequence into a list of beat counts to evaluate their understanding of note durations. The function should process the input string from left to right, identifying each note symbol and calculating its corresponding beat value, helping the learning system assess the student's grasp of basic rhythm concepts.
    
    >>>f('o o| .| o| o| .| .| .| .| o o')
    [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]
    """
    note_map = {'o': 4, 'o|': 2, '.|': 1}
    return [note_map[x] for x in a.split(' ') if x]
