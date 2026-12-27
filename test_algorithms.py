
from sorting import (
    bubble_sort,
    selection_sort,
    insertion_sort,
    merge_sort,
    quick_sort,
    heap_sort
)

from searching import (
    linear_search,
    binary_search,
    jump_search
)

# Test sorting algorithms
sorting_algorithms = [
    bubble_sort,
    selection_sort,
    insertion_sort,
    merge_sort,
    quick_sort,
    heap_sort
]

for algorithm in sorting_algorithms:
    result = algorithm([8, 3, 5, 1, 9, 2])

    assert result == [1, 2, 3, 5, 8, 9], (
        f"{algorithm.__name__} failed"
    )

    print(algorithm.__name__, "PASSED")


# Test searching algorithms
assert linear_search([8, 3, 5, 1], 5) == 2

assert binary_search([8, 3, 5, 1], 5) == 2

assert jump_search([8, 3, 5, 1], 5) == 2

print("All searching algorithms PASSED")


# -----------------------------------
# PATHFINDING TESTS
# -----------------------------------

from pathfinding import bfs, dfs, dijkstra, a_star

# Unweighted graph for BFS and DFS
graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C"]
}

# BFS should find a shortest path
bfs_path = bfs(graph, "A", "D")

assert bfs_path in [
    ["A", "B", "D"],
    ["A", "C", "D"]
]

print("BFS PASSED")

# DFS should return a valid path
dfs_path = dfs(graph, "A", "D")

assert dfs_path in [
    ["A", "B", "D"],
    ["A", "C", "D"]
]

print("DFS PASSED")


# Weighted graph for Dijkstra and A*
weighted_graph = {
    "A": [("B", 3), ("C", 5)],
    "B": [("A", 3), ("D", 4)],
    "C": [("A", 5), ("D", 3)],
    "D": [("B", 4), ("C", 3)]
}

positions = {
    "A": (0, 0),
    "B": (2, 0),
    "C": (0, 3),
    "D": (3, 3)
}

# Dijkstra
path, cost = dijkstra(weighted_graph, "A", "D")

assert path == ["A", "B", "D"]
assert cost == 7

print("Dijkstra PASSED")

# A*
path, cost = a_star(
    weighted_graph, "A", "D", positions
)

assert path == ["A", "B", "D"]
assert cost == 7

print("A* PASSED")


# -----------------------------------
# GRAPH ALGORITHM TESTS
# -----------------------------------

from graph_algorithms import prims, kruskals

mst_graph = {
    "A": [("B", 2), ("D", 6)],
    "B": [("A", 2), ("C", 3), ("D", 4)],
    "C": [("B", 3), ("D", 1)],
    "D": [("A", 6), ("B", 4), ("C", 1)]
}

# Prim's Algorithm
mst, weight = prims(mst_graph, "A")

assert weight == 6
assert len(mst) == 3

print("Prim's Algorithm PASSED")

# Kruskal's Algorithm
mst, weight = kruskals(mst_graph)

assert weight == 6
assert len(mst) == 3

print("Kruskal's Algorithm PASSED")


# -----------------------------------
# MATHEMATICAL ALGORITHM TESTS
# -----------------------------------

from mathematical import (
    euclidean_gcd,
    sieve_of_eratosthenes
)

assert euclidean_gcd(48, 18) == 6
assert euclidean_gcd(100, 25) == 25
assert euclidean_gcd(17, 13) == 1

print("Euclidean GCD PASSED")

assert sieve_of_eratosthenes(10) == [2, 3, 5, 7]
assert sieve_of_eratosthenes(30) == [
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29
]

print("Sieve of Eratosthenes PASSED")

print("\nALL 17 ALGORITHM TESTS PASSED!")
