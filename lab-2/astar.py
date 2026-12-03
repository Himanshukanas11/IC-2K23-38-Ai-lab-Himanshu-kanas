
# A* Search Algorithm in Python

import heapq

def astar(graph, heuristic, start, goal):

    priority_queue = []

    heapq.heappush(priority_queue, (0, start))

    g_cost = {start: 0}

    visited = set()

    while priority_queue:

        f, current = heapq.heappop(priority_queue)

        if current == goal:
            print("Goal Found!")
            print("Total Cost:", g_cost[current])
            return

        if current in visited:
            continue

        visited.add(current)

        for neighbour, cost in graph[current]:

            new_cost = g_cost[current] + cost

            if neighbour not in g_cost or new_cost < g_cost[neighbour]:

                g_cost[neighbour] = new_cost

                f_cost = new_cost + heuristic[neighbour]

                heapq.heappush(
                    priority_queue,
                    (f_cost, neighbour)
                )

    print("Goal not found!")


# Graph with edge costs
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 2), ('E', 5)],
    'C': [('E', 1)],
    'D': [('G', 3)],
    'E': [('G', 2)],
    'G': []
}

# Heuristic values
heuristic = {
    'A': 5,
    'B': 4,
    'C': 3,
    'D': 3,
    'E': 1,
    'G': 0
}

print("A* Search Algorithm")
astar(graph, heuristic, 'A', 'G')
