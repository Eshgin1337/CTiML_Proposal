def f(a):
    """
    A city's traffic management system needs to optimize traffic light timing based on traffic density measurements collected from various checkpoints throughout the day. The system has recorded N traffic density readings, where each reading represents vehicles per minute at different times. These readings are stored in sequence but may not reflect the optimal traffic flow pattern. The traffic department wants to determine if they can achieve a smooth, gradually increasing traffic flow by implementing time-offset adjustments to their traffic light system. Each time-offset adjustment shifts all traffic density readings one position later in the day, with the last reading moving to the earliest time slot. The goal is to determine whether it's possible to achieve a non-decreasing sequence of traffic density measurements through these time-offset adjustments alone. This would indicate that a simple adjustment of signal timing could create an optimal traffic flow pattern. If no traffic data is available for analysis, the system should consider it as a manageable scenario. The system must account for the fact that each checkpoint provides unique traffic density measurements, as no two points in the network experience exactly the same traffic volume simultaneously. The traffic management team needs to know if they can achieve this optimal flow pattern through time-offset adjustments only, without implementing any other traffic control measures. If such an arrangement is possible, the system should indicate success; otherwise, it should indicate that additional traffic management strategies need to be considered.
    

    """
    if len(a)==0:
      return True
    sorted_array=sorted(a)
    my_arr=[]
    
    min_value=min(a)
    min_index=a.index(min_value)
    my_arr=a[min_index:]+a[0:min_index]
    for i in range(len(a)):
      if my_arr[i]!=sorted_array[i]:
        return False
    return True
