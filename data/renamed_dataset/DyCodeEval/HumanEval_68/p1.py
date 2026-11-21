def f(a):
    """
    In a social media content recommendation system, you need to analyze a sequence of user engagement scores to identify the most minimal yet meaningful interaction. You are given an array of engagement scores where even numbers represent active interactions (likes, comments) and odd numbers represent passive views. Your task is to find the post with the lowest active engagement score in the feed. The system should return both the engagement score and the post's position in the feed (zero-based index) as a pair [engagement_score, position]. If multiple posts share the same lowest active engagement score, return the one that appears earliest in the feed. If there are no posts with active engagement (even scores) or the feed is empty, return an empty array []. The engagement scores are non-negative integers, and the feed can contain up to 10000 posts. Each engagement score in the feed ranges from 0 to any positive integer value. The result will help determine the minimum engagement threshold for future content recommendations.
    

    """
    if(len(a) == 0): return []
    evens = list(filter(lambda x: x%2 == 0, a))
    if(evens == []): return []
    return [min(evens), a.index(min(evens))]
