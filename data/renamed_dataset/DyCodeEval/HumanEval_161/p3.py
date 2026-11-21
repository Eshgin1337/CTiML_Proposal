def f(a):
    """
    Design a text formatting checker for an automated student writing assessment system that processes submitted text entries. The system needs to analyze each character in the student's submission and perform case transformation on alphabetical characters while preserving all other elements. For any letter encountered in the submission, the system should switch its case from lowercase to uppercase or vice versa. If the submission contains only non-alphabetical characters (such as numbers or punctuation marks), the system should reverse the entire input. The checker must maintain the original position of all non-alphabetical characters while transforming the cases of letters, ensuring proper assessment of formatting rules.
    

    """
    flg = 0
    idx = 0
    new_str = list(a)
    for i in a:
        if i.isalpha():
            new_str[idx] = i.swapcase()
            flg = 1
        idx += 1
    a = ""
    for i in new_str:
        a += i
    if flg == 0:
        return a[len(a)::-1]
    return a
