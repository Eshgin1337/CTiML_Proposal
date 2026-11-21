def f(a):
    """
    As part of a local event recommendation system, you need to analyze a list of event popularity scores to find the most accessible family-friendly event. Each event has a popularity score, where even scores indicate family-friendly events, and the event's position in the list represents its chronological order in the recommendation queue. Your task is to identify the family-friendly event with the lowest popularity score (making it most accessible) and return both its score and position in the queue. If multiple family-friendly events share the same lowest score, prioritize the one that appears earlier in the queue. Return the result as [score, position] for the selected event. If no family-friendly events are available (no even scores) or the event list is empty, return an empty list. The event scores are non-negative integers, and you'll be working with event lists containing between 1 and 10000 events. For example, in a list of events with popularity scores [5, 0, 3, 0, 4, 2], you should return [0, 1] as the first zero represents the most accessible family-friendly event that appears earliest in the queue.
    

    """
    if(len(a) == 0): return []
    evens = list(filter(lambda x: x%2 == 0, a))
    if(evens == []): return []
    return [min(evens), a.index(min(evens))]
