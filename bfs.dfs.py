from collections import deque

graph = {}

def add_edge(u, v):
    if u not in graph:
        graph[u] = []
    graph[u].append(v)

# BFS
def bfs(start, goal):
    visited = set()
    queue = deque([[start]])

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)
            for neighbor in graph.get(node, []):
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)
    return None

# DFS
def dfs(start, goal, path=[], visited=set()):
    path = path + [start]

    if start == goal:
        return path

    visited.add(start)

    for neighbor in graph.get(start, []):
        if neighbor not in visited:
            result = dfs(neighbor, goal, path, visited)
            if result:
                return result
    return None

# Example Graph Input
edges = [
    ("A", "B"), ("A", "C"),
    ("B", "D"), ("C", "D"),
    ("D", "E")
]

for u, v in edges:
    add_edge(u, v)

start = "A"
goal = "E"

print("BFS Path:", bfs(start, goal))
print("DFS Path:", dfs(start, goal))