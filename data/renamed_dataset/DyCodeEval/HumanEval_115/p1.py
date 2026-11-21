import math

def f(a, b):
    """
    In a busy Intensive Care Unit (ICU), you oversee a monitoring system that tracks multiple patients' vital signs over time. The system generates a grid where each row represents a different patient's continuous monitoring data, and each "1" indicates a moment when that patient's vital signs exceeded critical thresholds requiring immediate medical intervention. Each healthcare provider on duty can effectively respond to a fixed number of critical events during one monitoring cycle. Your task is to determine the minimum number of monitoring cycles needed for the available healthcare providers to address all critical events, ensuring every patient receives necessary care. For example, if three patients are being monitored over four time intervals, and a provider can handle two critical events per cycle, you need to calculate how many cycles it will take to address all alerts. The monitoring data is represented as a grid where each row corresponds to a patient's timeline, each column represents a specific time interval, and binary values indicate whether intervention is needed (1) or not (0). The provider capacity represents how many critical events they can handle in a single monitoring cycle. Your solution must determine the minimum number of monitoring cycles required to address all critical events across all patients.
    

    """
    return sum([math.ceil(sum(arr)/b) for arr in a])
