from typing import List


def filter_by_prefix(strings: List[str], prefix: str) -> List[str]:
    """ For a given string, flip lowercase characters to uppercase and uppercase to lowercase.
    >>> flip_case('Hello')
    'hELLO'
    """
    return [x for x in strings if x.startswith(prefix)]
