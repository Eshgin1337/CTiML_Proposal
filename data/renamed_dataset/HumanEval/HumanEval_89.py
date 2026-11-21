def f(a):
    """Create a function f that takes a string as an argument and
    returns a string encrypted with the alphabet being rotated. 
    The alphabet should be rotated in a manner such that the letters 
    shift down by two multiplied to two places.
    For example:
    f('hi') returns 'lm'
    f('asdfghjkl') returns 'ewhjklnop'
    f('gf') returns 'kj'
    f('et') returns 'ix'
    """
    d = 'abcdefghijklmnopqrstuvwxyz'
    out = ''
    for c in a:
        if c in d:
            out += d[(d.index(c)+2*2) % 26]
        else:
            out += c
    return out
