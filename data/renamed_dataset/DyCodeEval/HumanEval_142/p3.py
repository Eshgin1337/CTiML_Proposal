def f(a):
    """
    A delivery fleet management system needs to calculate adjusted route durations based on real-time traffic and weather conditions. Given a list of route time variations (in minutes) from standard delivery times, the system must apply specific adjustments based on zone conditions. For high-traffic zones (occurring at every third route in the sequence), the time variation must be squared to account for congestion uncertainty. For weather-affected zones (occurring at every fourth route in the sequence, excluding those already adjusted for traffic), the time variation must be cubed to account for severe weather impact. Routes that are neither in high-traffic zones nor weather-affected zones maintain their original time variations. Calculate the total adjusted route duration by summing all modified and unmodified time variations across all routes.
    

    """
    result =[]
    for i in range(len(a)):
        if i %3 == 0:
            result.append(a[i]**2)
        elif i % 4 == 0 and i%3 != 0:
            result.append(a[i]**3)
        else:
            result.append(a[i])
    return sum(result)
