import heapq

def dijkstra(graph, start):
    """Calculates shortest paths using a priority queue (binary heap)."""
    # Initialize distances with infinity
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    
    # Priority queue stores (distance, vertex)
    priority_queue = [(0, start)]

    while priority_queue:
        current_dist, u = heapq.heappop(priority_queue)
        
        # Skip if a shorter path to this node was already found
        if current_dist > distances[u]:
            continue

        for v, weight in graph[u].items():
            distance = current_dist + weight
            # Relaxation step
            if distance < distances[v]:
                distances[v] = distance
                heapq.heappush(priority_queue, (distance, v))
                
    return distances