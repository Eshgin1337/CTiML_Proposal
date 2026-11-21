def f(a):
    """
    As part of a patient monitoring system, analyze a composite vital sign reading to determine the distribution of even and odd digits within the measurement. Write a function that takes a single vital sign reading as input and returns a pair of values indicating the count of even and odd digits in that reading, which helps identify potential recording anomalies. This validation step is crucial for ensuring measurement accuracy and detecting patterns that might indicate significant changes in patient health status.
    

    """
    even_count = 0
    odd_count = 0
    for i in str(abs(a)):
        if int(i)%2==0:
            even_count +=1
        else:
            odd_count +=1
    return (even_count, odd_count)
