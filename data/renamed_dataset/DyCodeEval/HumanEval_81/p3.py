def f(a):
    """
    A prestigious university is implementing a new automated grading system to streamline their end-of-semester grade processing. The system needs to convert numerical Grade Point Averages (GPAs) to standardized letter grades for academic transcripts and student records. The university's academic affairs office has established a specific GPA-to-letter grade conversion scale that must be strictly followed. The scale defines that a 4.0 GPA earns an A+, above 3.7 earns an A, above 3.3 earns an A-, above 3.0 earns a B+, above 2.7 earns a B, above 2.3 earns a B-, above 2.0 earns a C+, above 1.7 earns a C, above 1.3 earns a C-, above 1.0 earns a D+, above 0.7 earns a D, above 0.0 earns a D-, and exactly 0.0 earns an E. The registrar's office has provided a dataset containing student GPAs and needs a function that can automatically convert these numerical scores into their corresponding letter grades. The function must process multiple student GPAs simultaneously and return an array of letter grades in the same order as the input GPAs. The system must maintain precise accuracy in grade conversion as these results will be used for official academic records and transcripts. The conversion must handle any valid GPA value between 0.0 and 4.0, inclusive. The system should process the grades without modifying the original GPA values, ensuring data integrity throughout the conversion process. The function must be capable of handling varying numbers of student records, from individual cases to large class sizes. All letter grades must be returned in the correct format with the appropriate plus (+) or minus (-) symbols where applicable. The output must strictly adhere to the university's grading policy without any deviations or exceptions. The system should maintain consistency in grade conversion across all departments and academic programs within the university.
    

    """

   
    letter_grade = []
    for gpa in a:
        if gpa == 4.0:
            letter_grade.append("A+")
        elif gpa > 3.7:
            letter_grade.append("A")
        elif gpa > 3.3:
            letter_grade.append("A-")
        elif gpa > 3.0:
            letter_grade.append("B+")
        elif gpa > 2.7:
            letter_grade.append("B")
        elif gpa > 2.3:
            letter_grade.append("B-")
        elif gpa > 2.0:
            letter_grade.append("C+")
        elif gpa > 1.7:
            letter_grade.append("C")
        elif gpa > 1.3:
            letter_grade.append("C-")
        elif gpa > 1.0:
            letter_grade.append("D+")
        elif gpa > 0.7:
            letter_grade.append("D")
        elif gpa > 0.0:
            letter_grade.append("D-")
        else:
            letter_grade.append("E")
    return letter_grade
