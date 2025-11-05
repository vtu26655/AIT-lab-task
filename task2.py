from collections import deque

# Weighted graph (Adjacency list with costs)
graph = {
    'A': {'B': 2, 'C': 4},
    'B': {'A': 2, 'D': 3, 'E': 1},
    'C': {'A': 4, 'F': 5},
    'D': {'B': 3},
    'E': {'B': 1, 'F': 2},
    'F': {'C': 5, 'E': 2}
}

# ---------- BFS with total cost ----------
def bfs_with_cost(start_node):
    visited = set()
    queue = deque([start_node])
    total_cost = 0
    print("BFS Traversal with Costs:")

    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.add(node)
            print(f"Visited: {node}")
            for neighbor, cost in graph[node].items():
                if neighbor not in visited:
                    total_cost += cost
                    queue.append(neighbor)

    print(f"\nTotal Traversal Cost (BFS): {total_cost}\n")

# ---------- DFS with total cost ----------
def dfs_with_cost(node, visited=None, total_cost=0):
    if visited is None:
        visited = set()
        print("DFS Traversal with Costs:")

    visited.add(node)
    print(f"Visited: {node}")

    for neighbor, cost in graph[node].items():
        if neighbor not in visited:
            total_cost += cost
            total_cost = dfs_with_cost(neighbor, visited, total_cost)

    return total_cost

# ---------- Specific Path Cost ----------
def calculate_path_cost(path):
    total_cost = 0
    for i in range(len(path) - 1):
        u, v = path[i], path[i + 1]
        if v in graph[u]:
            total_cost += graph[u][v]
        else:
            print(f"No direct edge between {u} and {v}")
            return None
    return total_cost

# ---------- Run ----------
bfs_with_cost('A')
dfs_total = dfs_with_cost('A')
print(f"\nTotal Traversal Cost (DFS): {dfs_total}")

# Specific path example: A → B → E → F
path = ['A', 'B', 'E', 'F']
path_cost = calculate_path_cost(path)
if path_cost is not None:
    print(f"\nCost of path {' -> '.join(path)} = {path_cost}")
