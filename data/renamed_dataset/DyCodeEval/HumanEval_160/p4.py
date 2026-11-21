def f(a, b):
    """
    In a bank's real-time fraud detection system, you need to develop a rule evaluation engine that processes transaction metrics sequentially. The system receives two lists: a fraud_rules list containing mathematical operations ('+', '-', '*', '//', '**') representing different fraud detection rules, and a metrics list containing non-negative integer values representing transaction metrics (amount, frequency, risk scores, time intervals). The engine must apply these fraud detection rules in sequence to evaluate the composite fraud risk score. The fraud_rules list will always contain one less element than the metrics list, as each operation combines two metrics. The metrics list must contain at least two values, and the fraud_rules list must contain at least one operation. Your task is to implement this rule evaluation engine that processes these lists and returns the final fraud risk score based on the sequential application of the rules to the metrics. For example, with fraud_rules ['+', '*', '-'] and metrics [2, 3, 4, 5], the evaluation would process as 2 + 3 * 4 - 5, yielding a final risk score of 9.
    

    """
    expression = str(b[0])
    for oprt, oprn in zip(a, b[1:]):
        expression+= oprt + str(oprn)
    return eval(expression)
