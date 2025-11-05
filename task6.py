# N-Color Graph Problem (Backtracking)

def is_safe(node, graph, colors, color):
    """Check if assigning 'color' to 'node' is safe (no adjacent same color)."""
    for neighbor in graph[node]:
        if colors[neighbor] == color:
            return False
    return True

def graph_coloring_util(graph, m, colors, node):
    """Recursive backtracking utility."""
    if node == len(graph):
        return True  # all vertices colored

    for c in range(1, m + 1):
        if is_safe(node, graph, colors, c):
            colors[node] = c
            if graph_coloring_util(graph, m, colors, node + 1):
                return True
            colors[node] = 0  # backtrack
    return False

def graph_coloring(graph, m):
    n = len(graph)
    colors = [0] * n
    if not graph_coloring_util(graph, m, colors, 0):
        print("No solution exists using", m, "colors.")
        return
    print("Solution exists: Following are the assigned colors:")
    for i, c in enumerate(colors):
        print(f"Vertex {i} ---> Color {c}")

# Example graph (Adjacency list)
# Graph: 0--1--2
#        |  |  |
#        3--4--5
graph = {
    0: [1, 3],
    1: [0, 2, 4],
    2: [1, 5],
    3: [0, 4],
    4: [1, 3, 5],
    5: [2, 4]
}

# Number of colors
m = 3
graph_coloring(graph, m)
