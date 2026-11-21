def f(a, b):
    """
    Design a text filtering system for an automated essay evaluation tool that processes student submissions. The system needs to remove specified unwanted characters from the student's text and then determine if the filtered text exhibits perfect symmetry (reads the same forwards and backwards), which could indicate potential patterns of repetitive writing. The system should take the original submission text and a list of characters to be filtered out as inputs. After removing all instances of the specified characters from the text, the system must check if the remaining text is symmetrical and return both the filtered text and a True/False indicator of symmetry. The system will help teachers identify both problematic character usage and repetitive writing patterns in student submissions.
    

    """
    a = ''.join([char for char in a if char not in b])
    return (a,a[::-1] == a)
