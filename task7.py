from collections import deque

# Define map adjacency (graph of locations)
adj = {
    'A': ['B'],
    'B': ['A', 'C'],
    'C': ['B']
}

banana_loc = 'C'   # banana hanging at C

# State represented as tuple:
# (monkey_loc, box_loc, monkey_on_box (bool), monkey_has_banana (bool))
def neighbors(state):
    monkey_loc, box_loc, on_box, has_banana = state
    succs = []

    # 1) MOVE: monkey moves to neighbor (can't move while on box)
    if not on_box:
        for n in adj[monkey_loc]:
            new_state = (n, box_loc, False, has_banana)
            action = f"Move {monkey_loc} -> {n}"
            succs.append((new_state, action))

    # 2) PUSH: if monkey and box at same loc and monkey not on box, push both to neighbor
    if not on_box and monkey_loc == box_loc:
        for n in adj[box_loc]:
            # push box from box_loc -> n (monkey moves with it)
            new_state = (n, n, False, has_banana)
            action = f"Push box {box_loc} -> {n} (monkey walks with box)"
            succs.append((new_state, action))

    # 3) CLIMB: monkey climbs onto box (must be same location and not already on box)
    if not on_box and monkey_loc == box_loc:
        new_state = (monkey_loc, box_loc, True, has_banana)
        action = f"Climb on box at {monkey_loc}"
        succs.append((new_state, action))

    # 4) GET_DOWN: monkey gets down from box
    if on_box:
        new_state = (monkey_loc, box_loc, False, has_banana)
        action = f"Get down from box at {monkey_loc}"
        succs.append((new_state, action))

    # 5) GRAB: monkey grabs banana if on box and box is at banana location
    if on_box and (box_loc == banana_loc) and not has_banana:
        new_state = (monkey_loc, box_loc, True, True)
        action = f"Grab banana at {banana_loc}"
        succs.append((new_state, action))

    return succs

def bfs_plan(start_state):
    goal_test = lambda s: s[3] is True  # monkey_has_banana
    queue = deque()
    queue.append(start_state)
    parent = {start_state: None}
    parent_action = {start_state: None}

    while queue:
        s = queue.popleft()
        if goal_test(s):
            # reconstruct path
            path = []
            cur = s
            while cur is not None:
                a = parent_action[cur]
                path.append((cur, a))
                cur = parent[cur]
            path.reverse()
            return path  # list of (state, action) from start (first action None)
        for (ns, action) in neighbors(s):
            if ns not in parent:
                parent[ns] = s
                parent_action[ns] = action
                queue.append(ns)
    return None

# Example initial state:
start = ('A', 'B', False, False)  # monkey at A, box at B, not on box, doesn't have banana

plan = bfs_plan(start)
if plan is None:
    print("No plan found.")
else:
    print("Plan found! Steps:")
    for idx, (state, action) in enumerate(plan):
        monkey_loc, box_loc, on_box, has_banana = state
        if idx == 0:
            print(f"  Step {idx}: Start -> {state}")
            continue
        print(f"  Step {idx}: {action}  => state {state}")
    print(f"Total steps (actions): {len(plan)-1}")
