def f(a):
    """
    Design an encryption function for a bank's fraud detection system that secures merchant transaction codes before transmission. The function should take a merchant code string as input and transform each character by shifting it forward in the alphabet by a factor of four positions (2*2). The encrypted output must maintain the same length as the input string and preserve the sequential relationship between characters, ensuring the fraud detection patterns remain analyzable while protecting sensitive transaction data.
    

    """
    d = 'abcdefghijklmnopqrstuvwxyz'
    out = ''
    for c in a:
        if c in d:
            out += d[(d.index(c)+2*2) % 26]
        else:
            out += c
    return out
