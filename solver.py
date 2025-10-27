
from typing import List, Tuple

def cheapest_flight_within_k_stops(n: int, flights: List[Tuple[int,int,int]], source: int, destination: int, K: int) -> int:
    """Bellman-Ford like approach limited to K+1 edges (K stops).
    n: number of nodes (0..n-1)
    flights: list of (u,v,w)
    source, destination: source and destination
    K: maximum stops allowed
    Returns the minimum cost or -1 if not reachable under constraints.
    """
    # Initialize distances to inf except src
    INF = 10**18
    distances = [INF] * n
    distances[source] = 0

    # We relax edges up to K+1 times (paths with up to K stops => up to K+1 edges)
    for i in range(K+1):
        temp = distances.copy()
        for src,dst,cost in flights:
            if distances[src] != INF and distances[src] + cost < temp[dst]:
                temp[dst] = distances[src] + cost
        distances = temp
    return -1 if distances[destination] == INF else distances[destination]
