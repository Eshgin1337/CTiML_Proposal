import math

def f(a, b):
    """
    A fleet management company needs to schedule maintenance appointments for their vehicles based on sensor data. Each vehicle in the fleet is equipped with multiple diagnostic sensors that monitor different components, and the data is represented in a maintenance matrix. In this matrix, each row corresponds to a different vehicle, and each column represents a specific sensor reading over time, where 1 indicates a maintenance need and 0 indicates normal operation. The company's service center can handle a fixed number of maintenance issues per appointment, defined as the service capacity. When scheduling maintenance, a vehicle must be completely serviced before moving to the next one, and partial servicing is allowed within the capacity limits. Given the maintenance matrix and service center capacity, determine the minimum number of service appointments needed to address all maintenance issues across the fleet. The maintenance matrix will have between 1 and 100 vehicles, each with 1 to 100 sensor readings, and the service center capacity will be between 1 and 10 issues per appointment.
    

    """
    return sum([math.ceil(sum(arr)/b) for arr in a])
