def f(e, g):
    """
    As an ER staffing coordinator, you need to determine if proposed staffing adjustments will result in whole-number shift assignments to maintain proper coverage. Given two ratios - the first representing the proportion of standard shift hours needed (formatted as "hours-needed/standard-shift-length"), and the second representing the staffing multiplier due to expected patient volume (formatted as "multiplier-numerator/multiplier-denominator") - develop a system to verify if their product yields a whole number of required staff hours. The system should return True if the multiplication of these ratios results in a whole number of hours, and False otherwise. Both ratios will be provided as fractions with positive whole numbers, and you can assume all denominators are non-zero. This validation is crucial for creating feasible staff schedules that align with hospital labor regulations and ensure optimal patient care.
    

    """
    a, b = e.split("/")
    c, d = g.split("/")
    numerator = int(a) * int(c)
    denom = int(b) * int(d)
    if (numerator/denom == int(numerator/denom)):
        return True
    return False
