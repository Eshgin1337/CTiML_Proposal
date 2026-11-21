def encode_cyclic(s: str):
    """
    returns encoded string by cycling groups of three characters.
    """
    groups = [s[3 * i:min(3 * i + 3, len(s))] for i in range((len(s) + 2) // 3)]
    groups = [group[1:] + group[0] if len(group) == 3 else group for group in groups]
    return ''.join(groups)

def f(a: str):
    """
    In an automated essay grading system, you need to decode student submissions that have been encrypted using a cyclic encoding method for privacy during transmission. The system receives an encoded string containing the student's essay and must convert it back to its original readable form for assessment. Your task is to implement a decoding function that reverses the cyclic encoding process to reveal the original text submission.
    

    """
    return encode_cyclic(encode_cyclic(a))
