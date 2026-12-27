
import heapq
import math
from collections import deque


# -----------------------------------
# 1. BREADTH-FIRST SEARCH (BFS)
# -----------------------------------

def bfs(graph, start, goal):

    # BFS uses a queue (First In, First Out)
    queue = deque([start])

    # Track discovered nodes
    visited = {start}

    # Store parents to reconstruct the path
    parent = {start: None}

    # Continue until all reachable nodes are explored
    while queue:

        # Remove the first node from the queue
        node = queue.popleft()

        # Check whether we reached the destination
        if node == goal:
            path = []

            # Trace backwards from the goal to the start
            while node is not None:
                path.append(node)
                node = parent[node]

            return path[::-1]

        # Explore the neighbouring nodes
        for neighbor in graph[node]:

            if neighbor not in visited:

                # Mark the neighbour as discovered
                visited.add(neighbor)

                # Record how we reached the neighbour
                parent[neighbor] = node

                # Add neighbour to the queue
                queue.append(neighbor)

    # Return empty list if the goal is unreachable
    return []


# -----------------------------------
# 2. DEPTH-FIRST SEARCH (DFS)
# -----------------------------------

def dfs(graph, start, goal):

    # DFS uses a stack (Last In, First Out)
    stack = [start]

    # Track discovered nodes
    visited = {start}

    # Store parents to reconstruct the path
    parent = {start: None}

    # Continue searching while the stack is not empty
    while stack:

        # Remove the most recently added node
        node = stack.pop()

        # Check whether the goal has been reached
        if node == goal:
            path = []

            # Trace backwards from goal to start
            while node is not None:
                path.append(node)
                node = parent[node]

            return path[::-1]

        # Explore neighbouring nodes
        for neighbor in graph[node]:

            if neighbor not in visited:

                # Mark the neighbour as discovered
                visited.add(neighbor)

                # Remember how we reached this node
                parent[neighbor] = node

                # Add neighbour to the stack
                stack.append(neighbor)

    # Return empty list if no path exists
    return []


# -----------------------------------
# 3. DIJKSTRA'S ALGORITHM
# -----------------------------------

def dijkstra(graph, start, goal):

    # Store shortest known distances from the start
    distances = {
        node: float("inf")
        for node in graph
    }

    # Distance from start to itself is zero
    distances[start] = 0

    # Record each node's parent
    parent = {start: None}

    # Priority queue stores (distance, node)
    priority_queue = [(0, start)]

    while priority_queue:

        # Remove the node with smallest distance
        current_distance, node = heapq.heappop(
            priority_queue
        )

        # Ignore outdated queue entries
        if current_distance > distances[node]:
            continue

        # Stop when the destination is reached
        if node == goal:
            break

        # Explore each neighbour and its edge weight
        for neighbor, weight in graph[node]:

            # Calculate distance through current node
            new_distance = current_distance + weight

            # Update if a shorter path is discovered
            if new_distance < distances[neighbor]:

                distances[neighbor] = new_distance
                parent[neighbor] = node

                # Insert updated distance into the queue
                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )

    # Check if the destination was reachable
    if distances[goal] == float("inf"):
        return [], float("inf")

    # Reconstruct shortest path
    path = []
    node = goal

    while node is not None:
        path.append(node)
        node = parent[node]

    # Return path and total distance
    return path[::-1], distances[goal]


# -----------------------------------
# 4. A* SEARCH
# -----------------------------------

def a_star(graph, start, goal, positions):

    # Estimate straight-line distance to the goal
    def heuristic(node):

        x1, y1 = positions[node]
        x2, y2 = positions[goal]

        return math.sqrt(
            (x2 - x1) ** 2 +
            (y2 - y1) ** 2
        )

    # Store the lowest known cost from start
    g_score = {
        node: float("inf")
        for node in graph
    }

    g_score[start] = 0

    # Store parents for path reconstruction
    parent = {start: None}

    # Priority queue stores (estimated total cost, node)
    priority_queue = [(heuristic(start), start)]

    while priority_queue:

        # Explore the node with lowest estimated cost
        current_f, node = heapq.heappop(
            priority_queue
        )

        # Ignore outdated queue entries
        if current_f > g_score[node] + heuristic(node):
            continue

        # Stop when destination is reached
        if node == goal:
            break

        # Explore neighbouring nodes
        for neighbor, weight in graph[node]:

            # Calculate new cost from start
            new_g = g_score[node] + weight

            # Check whether this route is shorter
            if new_g < g_score[neighbor]:

                g_score[neighbor] = new_g
                parent[neighbor] = node

                # f(n) = g(n) + h(n)
                f_score = new_g + heuristic(neighbor)

                # Add neighbour to priority queue
                heapq.heappush(
                    priority_queue,
                    (f_score, neighbor)
                )

    # Return no path if the goal is unreachable
    if g_score[goal] == float("inf"):
        return [], float("inf")

    # Reconstruct shortest path
    path = []
    node = goal

    while node is not None:
        path.append(node)
        node = parent[node]

    return path[::-1], g_score[goal]
