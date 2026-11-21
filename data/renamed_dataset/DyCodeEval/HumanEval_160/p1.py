def f(a, b):
    """
    A smart parking system needs to calculate dynamic pricing for parking spaces throughout the day using a series of price adjustment rules. The system receives two lists: a price_rules list containing mathematical operators ('+', '-', '*', '//') that represent different pricing adjustments between consecutive time periods, and a base_rates list containing the initial parking rates in dollars for each time slot. The price_rules list will always contain exactly one less element than the base_rates list, as each operator connects two consecutive rates. The system must apply these price adjustment rules sequentially to calculate the final parking rate, following standard mathematical order of operations. All base parking rates are non-negative integers, and there will always be at least two time periods (meaning at least one price adjustment rule). For example, if price_rules = ['+', '*', '-'] and base_rates = [2, 3, 4, 5], the final rate would be calculated as 2 + 3 * 4 - 5, resulting in 9 dollars.
    

    """
    expression = str(b[0])
    for oprt, oprn in zip(a, b[1:]):
        expression+= oprt + str(oprn)
    return eval(expression)
