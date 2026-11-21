def f(a):
    """
    As part of a credit card fraud detection system, you need to develop a checksum algorithm that processes transaction amounts to generate binary signatures. Given a transaction amount in cents (a), calculate the sum of all its individual digits and convert this sum to a binary number. This binary signature will be used as part of the fraud detection pattern analysis. The transaction amount will be a positive integer between 0 and 10000 cents (representing values from $0.00 to $100.00). For example, a transaction of 1000 cents ($10.00) should output "1" as its binary signature (1+0+0+0=1), while a transaction of 150 cents ($1.50) should output "110" as its binary signature (1+5+0=6). Your algorithm must return the binary signature as a string.
    

    """
    return bin(sum(int(i) for i in str(a)))[2:]
