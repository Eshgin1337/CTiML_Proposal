def f(a):
    """
    Design a bus occupancy prediction system for a transit route that calculates expected passenger loads at each stop. Given a bus stops along the route, determine the predicted passenger count at each stop using specific calculation methods. For even-numbered stops (representing peak hours), calculate the passenger count as the factorial of the stop number to account for rapid passenger accumulation during rush hours. For odd-numbered stops (representing regular hours), calculate the passenger count as the cumulative sum of passengers from stop 1 to that stop, reflecting gradual passenger buildup. Stop numbers start from 1, and the system should return predictions for all a stops in order. The predictions will help transit authorities optimize bus frequency and capacity allocation throughout the route to prevent overcrowding and maintain efficient service delivery. For example, with 5 stops, the system should predict passenger counts like [1, 2, 6, 24, 15], where even-numbered stops use factorial calculations and odd-numbered stops use cumulative sums.
    

    """
    ret = []
    for i in range(1,a+1):
        if i%2 == 0:
            x = 1
            for j in range(1,i+1): x *= j
            ret += [x]
        else:
            x = 0
            for j in range(1,i+1): x += j
            ret += [x]
    return ret
