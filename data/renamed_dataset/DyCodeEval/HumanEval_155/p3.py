def f(a):
    """
    As part of a delivery route optimization system, analyze a truck's ID number to determine its route compatibility. Return a pair of values indicating the count of highway-compatible digits (even) and local street-compatible digits (odd) within the ID. This analysis will help assign the most efficient route type based on the truck's designated identifier.
    

    """
    even_count = 0
    odd_count = 0
    for i in str(abs(a)):
        if int(i)%2==0:
            even_count +=1
        else:
            odd_count +=1
    return (even_count, odd_count)
