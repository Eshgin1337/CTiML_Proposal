def f(a):
    """
    Design a privacy protection system for a social network's friend recommendation messages that shifts each character in a user's private message using a double-rotation cipher. The system should process any text message by advancing each letter by four positions in the alphabet to secure sensitive information before storing it in the recommendation database. The encrypted message must maintain the same length as the original message while only transforming alphabetic characters.
    

    """
    d = 'abcdefghijklmnopqrstuvwxyz'
    out = ''
    for c in a:
        if c in d:
            out += d[(d.index(c)+2*2) % 26]
        else:
            out += c
    return out
