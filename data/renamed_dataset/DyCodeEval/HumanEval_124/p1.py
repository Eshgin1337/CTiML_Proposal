def f(a):
    """
    As part of a bank's credit scoring system, you need to implement a date validation function that ensures all transaction and payment dates are accurately recorded for credit assessment purposes. The function must verify that submitted transaction dates follow the bank's standardized format of mm-dd-yyyy and return True for valid dates and False for invalid ones. The validation rules require that the date string must not be empty, and the day value must fall within the correct range for each month: 31 days for months 1,3,5,7,8,10,12; 30 days for months 4,6,9,11; and up to 29 days for February. The month value in the transaction date must be between 1 and 12. The function must reject any dates using incorrect separators or formats to maintain data integrity in the credit scoring system. This validation is crucial for ensuring accurate payment history tracking and preventing errors in credit score calculations that could affect customer credit assessments. For regulatory compliance and audit purposes, the function must maintain consistent date formatting across all transaction records in the banking system.
    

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
