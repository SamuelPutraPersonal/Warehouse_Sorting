# utils.py

import heapq


# --- A* Pathfinding Algorithm ---
def a_star_pathfinding(grid, start, goal):
    """
    Finds the shortest path between a start and a goal location using the A* algorithm.
    """
    neighbors = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    pq = [(0, 0, start, [start])]
    visited = {start}

    while pq:
        f_cost, g_cost, current_node, path = heapq.heappop(pq)

        if current_node == goal:
            return path

        for dx, dy in neighbors:
            next_node = (current_node[0] + dx, current_node[1] + dy)

            if not (0 <= next_node[0] < len(grid[0]) and 0 <= next_node[1] < len(grid)):
                continue

            if grid[next_node[1]][next_node[0]] == "W":
                continue

            if next_node not in visited:
                visited.add(next_node)
                new_g_cost = g_cost + 1
                h_cost = abs(next_node[0] - goal[0]) + abs(next_node[1] - goal[1])
                new_f_cost = new_g_cost + h_cost
                new_path = path + [next_node]
                heapq.heappush(pq, (new_f_cost, new_g_cost, next_node, new_path))
    return None
