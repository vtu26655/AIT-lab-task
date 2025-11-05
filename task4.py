# Minimax algorithm implementation for a simple game tree

def minimax(depth, node_index, is_max, scores, height):
    # If we've reached a leaf node, return its value
    if depth == height:
        return scores[node_index]

    # If it's the maximizer's move
    if is_max:
        return max(
            minimax(depth + 1, node_index * 2, False, scores, height),
            minimax(depth + 1, node_index * 2 + 1, False, scores, height)
        )

    # If it's the minimizer's move
    else:
        return min(
            minimax(depth + 1, node_index * 2, True, scores, height),
            minimax(depth + 1, node_index * 2 + 1, True, scores, height)
        )

# Example leaf node scores
scores = [3, 5, 2, 9, 12, 5, 23, 23]

# Height of the game tree (log2 of number of leaves)
import math
tree_height = math.log2(len(scores))

# Start from the root (depth=0, node_index=0, MAX's turn)
optimal_value = minimax(0, 0, True, scores, tree_height)

print("Optimal value for the maximizer (best outcome):", optimal_value)
