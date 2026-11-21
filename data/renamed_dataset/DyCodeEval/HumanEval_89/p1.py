def f(a):
    """
    Design an encryption function for a student writing assessment system that securely stores submissions by shifting each letter in the text two positions forward in the alphabet multiplied by two. The function should process any length of text input and maintain consistent letter shifting throughout the encryption process. The encrypted output must preserve the original text structure while ensuring student submissions cannot be easily read without authorized decryption.
    

    """
    d = 'abcdefghijklmnopqrstuvwxyz'
    out = ''
    for c in a:
        if c in d:
            out += d[(d.index(c)+2*2) % 26]
        else:
            out += c
    return out
