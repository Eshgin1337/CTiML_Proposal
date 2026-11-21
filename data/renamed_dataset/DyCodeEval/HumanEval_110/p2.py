def f(a, b):
    """
    As a fleet manager, you need to determine if it's possible to optimize your primary fleet's delivery routes during peak traffic hours by exchanging routes with available alternatives. You have two lists of routes: one representing your primary fleet's current assignments and another containing alternative route options. Each route is represented by a number, where even numbers indicate routes with minimal traffic congestion and odd numbers represent routes with potential delays. Your task is to determine whether it's possible to exchange routes between the primary fleet and alternative options to ensure all primary fleet routes have minimal traffic congestion (even numbers). You can perform any number of route exchanges between the two lists. If it's possible to achieve all optimal routes for the primary fleet through exchanges, output "YES"; otherwise, output "NO". The route lists will always contain at least one route option.
    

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
            
