def f(a):
    """
    Design a feature for a social media friend recommendation system that analyzes a user's post history to identify their self-expression patterns. The system needs to count the number of personal statements in a user's post history, where a personal statement is defined as any sentence that begins with the word "I". Posts can contain multiple sentences, with each sentence ending in either a period, question mark, or exclamation mark. This analysis will help determine how frequently a user shares personal information, which is crucial for the recommendation algorithm to suggest potential friends with similar self-disclosure patterns. The system should process the entire post history as a single string and return the total count of personal statements found.
    
    >>>f("Hello world")
    0
    >>>f("The sky is blue. The sun is shining. I love this weather")
    1
    """
    import re
    sentences = re.split(r'[.?!]\s*', a)
    return sum(sentence[0:2] == 'I ' for sentence in sentences)
