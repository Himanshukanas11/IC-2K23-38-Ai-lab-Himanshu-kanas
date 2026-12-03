
# Best First Search Algorithm

import heapq

def best_first_search(graph, heuristic, start, goal):

    priority_queue = []

    heapq.heappush(priority_queue, (heuristic[start], start))

    visited = set()

    while priority_queue:

        h, node = heapq.heappop(priority_queue)

        if node in visited:
            continue

        print(node, end=" ")
        visited.add(node)

        if node == goal:
            print("\nGoal Found!")
            return

        for neighbour in graph[node]:

            if neighbour not in visited:
                heapq.heappush(
                    priority_queue,
                    (heuristic[neighbour], neighbour)
                )


# Graph
graph = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['E'],
    'D': [],
    'E': ['G'],
    'G': []
}

# Heuristic values
heuristic = {
    'A': 5,
    'B': 4,
    'C': 2,
    'D': 3,
    'E': 1,
    'G': 0
}

print("Best First Search Traversal:")
best_first_search(graph, heuristic, 'A', 'G')
