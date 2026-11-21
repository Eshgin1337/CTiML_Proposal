def f(a, b):
    """
    A school district is implementing a new standardization system where all final grades must be even numbers to simplify the reporting process. Given a student's current set of performance scores and a pool of alternative assessment scores, determine if it's possible to substitute some scores to achieve all even numbers in the student's final record. The performance scores are represented in two lists: the primary subject scores that need to be standardized, and the alternative assessment scores that can be used for substitution. There is no limit to how many score substitutions can be made between the two lists. The goal is to determine if it's possible to adjust the primary scores to contain only even numbers through these substitutions. If such an arrangement is possible, the system should indicate "YES"; if it's impossible to achieve all even numbers through any combination of substitutions, it should indicate "NO". All score lists will contain at least one grade.
    

    """
    odd = 0
    even = 0
    for i in a:
        if i%2 == 1:
            odd += 1
    for i in b:
        if i%2 == 0:
            even += 1
    if even >= odd:
        return "YES"
    return "NO"
            
