def f(a: list):
    """
    In a social networking platform's friend recommendation system, connection strengths between users are calculated using a weighted formula where different levels of social connections contribute to the overall recommendation score. The formula assigns weights to various connection metrics, where the first weight represents direct connections, the second weight represents mutual friends, the third weight represents second-degree connections, and so on. Each successive level represents increasingly distant social relationships in the network. Given an array of weights that determine the importance of each connection level in the recommendation algorithm, calculate how the recommendation strength changes (the rate of change) with respect to the social distance. The result should be expressed as a new array of weights representing the rate at which the recommendation strength changes across different connection levels. This derivative will help identify which social connection levels have the most significant impact on changing recommendation strengths between users.
    
    >>>f([3, 1, 2, 4, 5])
    [1, 4, 12, 20]
    >>>f([1, 2, 3])
    [2, 6]
    """
    return [(i * x) for i, x in enumerate(a)][1:]
