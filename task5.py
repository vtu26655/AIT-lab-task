import random
import math

# ---------- Problem Setup ----------
# Distance matrix between cities
distances = [
    [0, 2, 2, 5, 7],
    [2, 0, 4, 8, 2],
    [2, 4, 0, 1, 3],
    [5, 8, 1, 0, 2],
    [7, 2, 3, 2, 0]
]

num_cities = len(distances)
num_ants = 5
alpha = 1       # Importance of pheromone
beta = 2        # Importance of visibility (1/distance)
evaporation = 0.5
Q = 100         # Pheromone deposit factor
iterations = 50

# Initialize pheromone levels
pheromone = [[1 for _ in range(num_cities)] for _ in range(num_cities)]

def probability(i, j, visited):
    """Calculate transition probability from city i to city j."""
    if j in visited:
        return 0
    tau = pheromone[i][j] ** alpha
    eta = (1 / distances[i][j]) ** beta if distances[i][j] != 0 else 0
    return tau * eta

def choose_next_city(current_city, visited):
    probs = [probability(current_city, j, visited) for j in range(num_cities)]
    total = sum(probs)
    if total == 0:
        return random.choice([j for j in range(num_cities) if j not in visited])
    probs = [p / total for p in probs]
    return random.choices(range(num_cities), weights=probs)[0]

def route_length(route):
    length = 0
    for i in range(len(route) - 1):
        length += distances[route[i]][route[i + 1]]
    length += distances[route[-1]][route[0]]  # return to start
    return length

# ---------- ACO Algorithm ----------
best_route = None
best_length = float('inf')

for _ in range(iterations):
    all_routes = []
    for ant in range(num_ants):
        start = random.randint(0, num_cities - 1)
        route = [start]
        while len(route) < num_cities:
            next_city = choose_next_city(route[-1], route)
            route.append(next_city)
        all_routes.append(route)

    # Pheromone evaporation
    for i in range(num_cities):
        for j in range(num_cities):
            pheromone[i][j] *= (1 - evaporation)

    # Pheromone update
    for route in all_routes:
        L = route_length(route)
        for i in range(len(route) - 1):
            a, b = route[i], route[i + 1]
            pheromone[a][b] += Q / L
            pheromone[b][a] += Q / L
        # Return path
        pheromone[route[-1]][route[0]] += Q / L
        pheromone[route[0]][route[-1]] += Q / L

    # Track best route
    for route in all_routes:
        L = route_length(route)
        if L < best_length:
            best_route = route
            best_length = L

# ---------- Result ----------
print("Best route found:", best_route)
print("Best route length:", best_length)
