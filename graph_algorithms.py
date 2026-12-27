
import heapq

def prims(graph, start):

    # Track vertices already included in the MST
    visited = set()

    # Store the selected MST edges
    mst = []

    # Store the total weight of the MST
    total_weight = 0

    # Priority queue contains (weight, vertex, parent)
    priority_queue = [(0, start, None)]

    while priority_queue:

        # Remove the edge with the lowest weight
        weight, node, parent = heapq.heappop(priority_queue)

        # Skip vertices already included in the tree
        if node in visited:
            continue

        # Mark this vertex as visited
        visited.add(node)

        # Add the connecting edge, except for the start
        if parent is not None:
            mst.append((parent, node, weight))
            total_weight += weight

        # Examine the neighbouring vertices
        for neighbor, edge_weight in graph[node]:

            # Add edges leading to unvisited vertices
            if neighbor not in visited:
                heapq.heappush(
                    priority_queue,
                    (edge_weight, neighbor, node)
                )

    return mst, total_weight

#Testing Prism's Algorithm
if __name__ == "__main__":

    graph = {
        "A": [("B", 2), ("D", 6)],
        "B": [("A", 2), ("C", 3), ("D", 4)],
        "C": [("B", 3), ("D", 1)],
        "D": [("A", 6), ("B", 4), ("C", 1)]
    }

    mst, weight = prims(graph, "A")

    print("MST edges:", mst)
    print("Total weight:", weight)

def kruskals(graph):

    # Create a list containing all vertices
    vertices = list(graph.keys())

    # Initially, each vertex is its own parent
    parent = {v: v for v in vertices}

    # Store the rank of each disjoint set
    rank = {v: 0 for v in vertices}

    # Store all graph edges
    edges = []

    # Extract edges from the adjacency list
    for node in graph:
        for neighbor, weight in graph[node]:
            edges.append((weight, node, neighbor))

    # Sort edges in ascending order of weight
    edges.sort()

    # Find the representative of a vertex's set
    def find(node):

        # Apply path compression
        if parent[node] != node:
            parent[node] = find(parent[node])

        return parent[node]

    # Combine two disjoint sets
    def union(a, b):

        root_a = find(a)
        root_b = find(b)

        # A cycle would form if both nodes
        # already belong to the same set
        if root_a == root_b:
            return False

        # Union by rank
        if rank[root_a] < rank[root_b]:
            parent[root_a] = root_b

        elif rank[root_a] > rank[root_b]:
            parent[root_b] = root_a

        else:
            parent[root_b] = root_a
            rank[root_a] += 1

        return True

    # Store the selected MST edges
    mst = []
    total_weight = 0

    # Process edges from smallest to largest
    for weight, u, v in edges:

        # Add the edge only if it does not form a cycle
        if union(u, v):
            mst.append((u, v, weight))
            total_weight += weight

        # Stop when the MST contains V - 1 edges
        if len(mst) == len(vertices) - 1:
            break

    return mst, total_weight

#Testing Kruskal's algorithm
    
if __name__ == "__main__":

    graph = {
        "A": [("B", 2), ("D", 6)],
        "B": [("A", 2), ("C", 3), ("D", 4)],
        "C": [("B", 3), ("D", 1)],
        "D": [("A", 6), ("B", 4), ("C", 1)]
    }

    mst, weight = kruskals(graph)

    print("MST edges:", mst)
    print("Total weight:", weight)










