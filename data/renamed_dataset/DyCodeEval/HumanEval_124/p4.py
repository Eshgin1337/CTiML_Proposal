def f(a):
    """
    As part of a credit card fraud detection system, you need to implement a transaction date validator to identify potentially fraudulent purchases based on their timestamps. The validator must examine each transaction date and return True for legitimate dates and False for invalid ones. A transaction date is considered valid only if it meets all of the following criteria: the timestamp string must not be empty, days must be between 1-31 for months 1,3,5,7,8,10,12, between 1-30 for months 4,6,9,11, and between 1-29 for month 2, and months must fall between 1 and 12. The transaction date must strictly follow the format mm-dd-yyyy, where mm represents month, dd represents day, and yyyy represents year, with components separated by hyphens only. Any deviation from these rules, including incorrect separators (like slashes) or invalid day/month combinations, will flag the transaction date as invalid and potentially fraudulent. This validation serves as a critical first-line defense in preventing transaction timestamp manipulation, which is a common technique used in credit card fraud schemes.
    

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
