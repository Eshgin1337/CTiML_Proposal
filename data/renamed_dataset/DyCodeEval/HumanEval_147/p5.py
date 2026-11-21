def f(a):
    """
    A school district needs to analyze dropout risk patterns among their student population using a specialized risk scoring system. Given a total of a students in the analysis cohort, each student is assigned a risk score calculated by combining their attendance record and academic standing, where the ith student's risk score equals i² - i + 1. The district wants to identify groups of three students (with different index positions in the cohort) whose combined risk scores sum to a multiple of 3, as these represent high-priority intervention cases. The students in each group must be selected in sequential order based on their enrollment dates (i < j < k). Write a program that determines how many such three-student groups exist within the cohort that meet these criteria. The risk scores are stored in an array where each position represents a student's sequential enrollment order in the cohort.
    

    """
    A = [i*i - i + 1 for i in range(1,a+1)]
    ans = []
    for i in range(a):
        for j in range(i+1,a):
            for k in range(j+1,a):
                if (A[i]+A[j]+A[k])%3 == 0:
                    ans += [(A[i],A[j],A[k])]
    return len(ans)
