def f(a, b):
    """
    As a fleet manager for a delivery company, you need to locate all instances of specific delivery status codes across multiple delivery routes in the city. You are given a grid where each row represents a different delivery route, and the columns within each row represent sequential stops or checkpoints along that route. Each checkpoint is marked with a status code indicating various delivery conditions (such as high-priority packages, traffic congestion, or vehicle maintenance needs). Given this route grid and a particular status code, your task is to identify all locations where this status code appears and return their coordinates as (route_number, checkpoint_number) pairs, where numbering starts from 0. The coordinates must be sorted first by route number in ascending order, and within the same route, coordinates should be sorted by checkpoint number in descending order. This information will be used to optimize route planning and resource allocation across the delivery network. If no matching status codes are found, return an empty list. The system should work regardless of whether routes have an equal number of checkpoints or varying numbers of stops.
    

    """
    coords = [(i, j) for i in range(len(a)) for j in range(len(a[i])) if a[i][j] == b]
    return sorted(sorted(coords, key=lambda x: x[1], reverse=True), key=lambda x: x[0])
