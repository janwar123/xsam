













































































































































import time
from collections import deque

# Graph
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A'],
    'D': ['B', 'F'],
    'E': ['B', 'G', 'H'],
    'F': ['D'],
    'G': ['E', 'I', 'J'],
    'H': ['E', 'K'],
    'I': ['G', 'L'],
    'J': ['G', 'L'],
    'K': ['H'],
    'L': ['I', 'J']
}


# ---------------- BFS ----------------
def bfs(graph, start):
    visited = set()
    queue = deque()

    visited.add(start)
    queue.append(start)

    result = []

    while queue:
        node = queue.popleft()
        result.append(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return result


# ---------------- DFS ----------------
def dfs(graph, start):
    visited = set()
    result = []

    def dfs_recursive(node):
        visited.add(node)
        result.append(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs_recursive(neighbor)

    dfs_recursive(start)

    return result


# ==============================
# BFS Running Time
# ==============================

start_time = time.perf_counter()

bfs_result = bfs(graph, 'A')

end_time = time.perf_counter()

bfs_time = end_time - start_time


# ==============================
# DFS Running Time
# ==============================

start_time = time.perf_counter()

dfs_result = dfs(graph, 'A')

end_time = time.perf_counter()

dfs_time = end_time - start_time


# ==============================
# Display Results
# ==============================

print("BFS Traversal:", bfs_result)
print("BFS Running Time:", bfs_time, "seconds")

print()

print("DFS Traversal:", dfs_result)
print("DFS Running Time:", dfs_time, "seconds")

print()

print("Theoretical Time Complexity:")
print("BFS = O(V + E)")
print("DFS = O(V + E)")