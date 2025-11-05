from collections import deque

# Create a graph using adjacency list
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

# Breadth-First Search (BFS)
def bfs(start_node):
    visited = set()
    queue = deque([start_node])
    print("BFS Traversal:", end=" ")

    while queue:
        node = queue.popleft()
        if node not in visited:
            print(node, end=" ")
            visited.add(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)
    print()

# Depth-First Search (DFS)
def dfs(start_node, visited=None):
    if visited is None:
        visited = set()
        print("DFS Traversal:", end=" ")
    print(start_node, end=" ")
    visited.add(start_node)
    for neighbor in graph[start_node]:
        if neighbor not in visited:
            dfs(neighbor, visited)

# Run the searches
bfs('A')
dfs('A')
