def f(a):
    """
    A school counselor is analyzing student attendance patterns across two partial semester records to determine if merging them could create a viable full-semester attendance sequence. You are given two attendance pattern strings, where '(' represents a day of attendance and ')' represents an absence. The counselor needs to determine if these partial records can be combined in any order to create a balanced attendance pattern that meets academic requirements. A balanced pattern means that for each period of consistent attendance, there should be a corresponding period of attendance to complete the academic cycle. For example, the pattern '(())()' shows a valid balanced attendance cycle, while '())' represents an incomplete or imbalanced pattern. Your task is to determine if the two attendance records can be combined to create a valid academic attendance pattern. Return 'Yes' if a valid pattern can be created, and 'No' if it's impossible to create a balanced pattern from the given records.
    

    """
    def check(s):
        val = 0
        for i in s:
            if i == '(':
                val = val + 1
            else:
                val = val - 1
            if val < 0:
                return False
        return True if val == 0 else False

    S1 = a[0] + a[1]
    S2 = a[1] + a[0]
    return 'Yes' if check(S1) or check(S2) else 'No'
