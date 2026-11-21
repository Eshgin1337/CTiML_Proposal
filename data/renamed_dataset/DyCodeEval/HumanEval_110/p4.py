def f(a, b):
    """
    A hospital pharmacy needs to evaluate whether a patient's current medication regimen can be optimized for safety by exchanging some medications with alternatives from the hospital formulary. Given two lists - one containing the patient's current medication IDs and another containing available alternative medication IDs - determine if it's possible to create a completely safe medication regimen through medication exchanges. A medication ID that is even represents a safe medication, while an odd ID indicates a medication requiring monitoring. The goal is to determine if exchanges between current medications and alternatives can result in a regimen containing only safe medications (even IDs). If such exchanges can create a safe regimen, indicate "YES"; otherwise, indicate "NO". There is no limit to the number of medication exchanges that can be performed. The medication lists will always contain at least one medication ID.
    

    """
    odd = 0
    even = 0
    for i in a:
        if i%2 == 1:
            odd += 1
    for i in b:
        if i%2 == 0:
            even += 1
    if even >= odd:
        return "YES"
    return "NO"
            
