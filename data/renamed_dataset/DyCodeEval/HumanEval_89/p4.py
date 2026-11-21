def f(a):
    """
    Design an encryption function for a learning management system that secures student assessment responses before database storage. The function should take a student's submitted answer as input and transform each character by shifting it forward in the alphabet by a factor of four positions (2*2). The encryption must maintain consistency across all submissions, where the same input characters always produce the same encrypted output, such as 'hi' becoming 'lm' and 'et' becoming 'ix'.
    

    """
    d = 'abcdefghijklmnopqrstuvwxyz'
    out = ''
    for c in a:
        if c in d:
            out += d[(d.index(c)+2*2) % 26]
        else:
            out += c
    return out
