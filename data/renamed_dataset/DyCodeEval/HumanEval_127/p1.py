def f(a, b):
    """
    A bank's fraud detection system analyzes overlapping time windows of credit card transaction patterns to identify potential suspicious activity. The system compares two time periods: a baseline window representing the customer's normal transaction history and a current monitoring window. Each time window is represented as a closed interval of hours relative to the current time (e.g., (-3, -1) represents from 3 hours ago to 1 hour ago). For any given pair of time windows, the system needs to determine if the duration of their overlap exhibits a prime number of hours, which could indicate a specific pattern of fraudulent behavior. The baseline window's start time is always less than or equal to its end time, and the same applies to the monitoring window. If the overlapping duration is a prime number of hours, the system should flag it as "YES" for further investigation; otherwise, it should return "NO". When there is no overlap between the time windows, the system should return "NO" as there is no duration to analyze.
    

    """
    def is_prime(num):
        if num == 1 or num == 0:
            return False
        if num == 2:
            return True
        for i in range(2, num):
            if num%i == 0:
                return False
        return True

    l = max(a[0], b[0])
    r = min(a[1], b[1])
    length = r - l
    if length > 0 and is_prime(length):
        return "YES"
    return "NO"
