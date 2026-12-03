
# Hill Climbing Algorithm in AI

def hill_climbing(graph, start):

    current = start

    while True:

        neighbors = graph[current]

        if not neighbors:
            break

        # Find the best neighboring node
        best_neighbor = max(neighbors, key=lambda x: x[1])

        # Compare current value with neighbor value
        if best_neighbor[1] > current_values[current]:

            current = best_neighbor[0]

        else:
            break

    return current


# Values of nodes
current_values = {
    'A': 2,
    'B': 5,
    'C': 3,
    'D': 8,
    'E': 6
}

# Graph representation
graph = {
    'A': [('B', 5), ('C', 3)],
    'B': [('D', 8), ('E', 6)],
    'C': [],
    'D': [],
    'E': []
}

# Starting node
result = hill_climbing(graph, 'A')

print("Hill Climbing Result:", result)
print("Maximum Value:", current_values[result])
