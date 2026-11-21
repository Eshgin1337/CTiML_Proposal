from typing import List

def f(a: str) -> List[int]:
    """
    As a music education software developer, you need to create a function that analyzes student rhythm exercises to adjust lesson difficulty. The system receives a string of simplified musical notation where 'o' represents a whole note (4 beats), 'o|' represents a half note (2 beats), and '.|' represents a quarter note (1 beat). Your task is to parse this notation and calculate the duration of each note in beats, returning a list of integers that represents how long each note should be held. This analysis will help the software determine if students are ready to progress to more complex rhythm patterns or need additional practice with simpler note combinations.
    
    >>>f('o o| .| o| o| .| .| .| .| o o')
    [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]
    """
    note_map = {'o': 4, 'o|': 2, '.|': 1}
    return [note_map[x] for x in a.split(' ') if x]
