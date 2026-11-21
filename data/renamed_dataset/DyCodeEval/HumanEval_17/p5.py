from typing import List

def f(a: str) -> List[int]:
    """
    In an adaptive music learning platform, students are presented with simplified rhythm patterns using a basic notation system. The system needs to analyze student-input rhythm sequences where 'o' represents a whole note (4 beats), 'o|' represents a half note (2 beats), and '.|' represents a quarter note (1 beat). Create a function that processes these student-submitted rhythm patterns and converts them into a list of beat durations. The function should help the platform evaluate student understanding of basic rhythm concepts and adjust lesson difficulty accordingly.
    
    >>>f('o o| .| o| o| .| .| .| .| o o')
    [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]
    """
    note_map = {'o': 4, 'o|': 2, '.|': 1}
    return [note_map[x] for x in a.split(' ') if x]
