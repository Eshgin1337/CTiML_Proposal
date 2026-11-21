def f(a):
    """
    In a hospital's medication management system, you are given a chronological array of drug interaction risk scores for a patient's medication regimen. Each score is a non-negative integer where even numbers represent standardized, manageable risks (with 0 being no risk), and odd numbers represent non-standard risk levels. Your task is to identify the medication with the lowest manageable risk score that needs immediate attention. You should return both the risk score and its position in the chronological sequence (index) as a list [risk_score, index]. If multiple medications share the same lowest manageable risk score, return the one that was added to the regimen first (smallest index). If there are no manageable risks (no even numbers) in the medication list or if the list is empty, return an empty list []. The medication list length will be between 1 and 10000 inclusive, and all risk scores will be non-negative integers. Your analysis will help healthcare providers prioritize which medication interactions to address first in the patient's treatment plan.
    

    """
    if(len(a) == 0): return []
    evens = list(filter(lambda x: x%2 == 0, a))
    if(evens == []): return []
    return [min(evens), a.index(min(evens))]
