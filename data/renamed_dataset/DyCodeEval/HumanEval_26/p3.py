from typing import List

def f(a: List[int]) -> List[int]:
    """
    From a list of flagged content IDs in a social media platform's moderation queue, remove all content IDs that appear multiple times to create a deduplicated violation record. The order of the remaining unique content IDs must be preserved as they were originally flagged to maintain the chronological integrity of the moderation workflow. This filtered list will be used to streamline the moderation process by ensuring each distinct type of violation is reviewed only once.
    
    >>>f([1, 2, 3, 2, 4])
    [1, 3, 4]
    """
    import collections
    c = collections.Counter(a)
    return [n for n in a if c[n] <= 1]
