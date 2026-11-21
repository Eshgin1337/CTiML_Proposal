def f(a):
    """
    Design a function that validates event document names in a social networking platform's event recommendation system. The function should take a string representing an event document name and return 'Yes' if the name follows the platform's standardized format, or 'No' otherwise. An event document name is valid only when it meets all these requirements: it must begin with a letter (uppercase or lowercase) representing the event category, contain no more than three numerical characters for event subcategories, include exactly one dot separator, and end with one of the approved extensions ('txt' for event descriptions, 'exe' for event widgets, or 'dll' for event plugins). The portion of the name before the dot must not be empty and must start with a letter, while the portion after the dot must strictly be one of the three approved extensions. This naming convention ensures proper event categorization and system security within the platform's recommendation engine.
    

    """
    suf = ['txt', 'exe', 'dll']
    lst = a.split(sep='.')
    if len(lst) != 2:
        return 'No'
    if not lst[1] in suf:
        return 'No'
    if len(lst[0]) == 0:
        return 'No'
    if not lst[0][0].isalpha():
        return 'No'
    t = len([x for x in lst[0] if x.isdigit()])
    if t > 3:
        return 'No'
    return 'Yes'
