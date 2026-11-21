def f(a):
    """
    In a hospital's patient monitoring system, medical staff need to verify if patient record entries follow a consistent data entry format. Given a patient record dictionary containing vital signs and medical alerts, determine if all field names (dictionary keys) strictly follow either lowercase notation for routine measurements or uppercase notation for critical indicators. The system should confirm that either all field names are in lowercase (like "temp", "bp") or all are in uppercase (like "ALERT", "STATUS"), but not a mixture of both. Return True only if the record follows this consistent format and contains at least one field. If the record contains any non-string field names or is empty, return False. This validation ensures that medical staff can quickly distinguish between routine measurements and critical alerts while maintaining data consistency for accurate patient readmission risk assessment.
    

    """
    if len(a.keys()) == 0:
        return False
    else:
        state = "start"
        for key in a.keys():

            if isinstance(key, str) == False:
                state = "mixed"
                break
            if state == "start":
                if key.isupper():
                    state = "upper"
                elif key.islower():
                    state = "lower"
                else:
                    break
            elif (state == "upper" and not key.isupper()) or (state == "lower" and not key.islower()):
                    state = "mixed"
                    break
            else:
                break
        return state == "upper" or state == "lower" 
