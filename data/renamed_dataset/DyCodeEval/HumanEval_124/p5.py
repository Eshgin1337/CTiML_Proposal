def f(a):
    """
    As part of a hospital's bed management system, you need to implement a function that validates patient admission dates to ensure accurate capacity planning. The function must verify if a submitted admission date is valid according to the following healthcare scheduling protocols: The admission date must be provided in the standard hospital format of mm-dd-yyyy with hyphen separators. The month value must fall between 1 and 12, corresponding to the calendar year. For months January, March, May, July, August, October, and December (months 1,3,5,7,8,10,12), the day value must be between 1 and 31. For months April, June, September, and November (months 4,6,9,11), the day value must be between 1 and 30. For February (month 2), the day value must be between 1 and 29. The function should return True if the admission date meets all formatting and calendar rules, and False if any validation check fails. This validation is essential for maintaining accurate patient scheduling records and ensuring reliable bed capacity forecasting across the hospital system.
    

    """
    try:
        a = a.strip()
        month, day, year = a.split('-')
        month, day, year = int(month), int(day), int(year)
        if month < 1 or month > 12:
            return False
        if month in [1,3,5,7,8,10,12] and day < 1 or day > 31:
            return False
        if month in [4,6,9,11] and day < 1 or day > 30:
            return False
        if month == 2 and day < 1 or day > 29:
            return False
    except:
        return False

    return True
