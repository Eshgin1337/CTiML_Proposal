def f(a, b):
    """
    As a financial advisor, you need to calculate a customer's Budget Alignment Score by multiplying the last digit of their monthly income (in thousands) with the last digit of their monthly expenses (in hundreds). This score helps determine how well their spending aligns with their income bracket and influences personalized savings recommendations. The calculation must work with both positive and negative expense variations (where negative indicates under-budget spending). Your function should accept two numbers representing the full income and expense values but only utilize their respective unit digits for the final calculation. The resulting score will be used to categorize clients into different financial planning tiers and customize their wealth management strategies. For example, a client earning $148,000 with monthly expenses of $4,120 would have a Budget Alignment Score of 16 (8 × 2).
    

    """
    return abs(a % 10) * abs(b % 10)
