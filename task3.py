import heapq

# Define a weighted graph (adjacency list)
graph = {
    'A': {'B': 1, 'C': 3},
    'B': {'A': 1, 'D': 3, 'E': 1},
    'C': {'A': 3, 'F': 5},
    'D': {'B': 3, 'G': 2},
    'E': {'B': 1, 'G': 2, 'F': 4},
    'F': {'C': 5, 'E': 4, 'G': 1},
    'G': {'D': 2, 'E': 2, 'F': 1}
}

# Heuristic function (estimated distance to goal)
# These values are problem-dependent (like straight-line distance)
heuristic = {
    'A': 7,
    'B': 6,
    'C': 5,
    'D': 3,
    'E': 4,
    'F': 2,
    'G': 0
}

def a_star(start, goal):
    open_list = []  # Priority queue
    heapq.heappush(open_list, (0, start))
    
    came_from = {}      # To reconstruct path
    g_cost = {node: float('inf') for node in graph}
    g_cost[start] = 0

    f_cost = {node: float('inf') for node in graph}
    f_cost[start] = heuristic[start]

    while open_list:
        _, current = heapq.heappop(open_list)

        if current == goal:
            # Reconstruct path
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            path.reverse()
            print(f"Shortest Path: {' -> '.join(path)}")
            print(f"Total Cost: {g_cost[goal]}")
            return

        for neighbor, cost in graph[current].items():
            tentative_g = g_cost[current] + cost
            if tentative_g < g_cost[neighbor]:
                came_from[neighbor] = current
                g_cost[neighbor] = tentative_g
                f_cost[neighbor] = tentative_g + heuristic[neighbor]
                heapq.heappush(open_list, (f_cost[neighbor], neighbor))

    print("No path found.")

# ---------- Run ----------
a_star('A', 'G')
