from collections import deque
def bfs(start, goal, graph):
    queue = deque([(start, [start])])
    while queue:
        u, path = queue.popleft()
        
        if u == goal:
            return path
        for v in graph[u]:
            if v not in path:
                queue.append((v, path +[v]))
    
    return None


def dfs(start, goal, graph):
    stack = [(start, [start])]
    bPath = None
    while stack:
        u, path = stack.pop()
        
        if u == goal:
            if bPath is None or len(path) < len(bPath):
                bPath = path
        else:
            for v in reversed(graph[u]):
                if v not in path:
                    stack.append((v, path + [v]))
    return bPath

graph = {
    "S": ["A", "D"],
    "A": ["B", "C"],
    "B": ["G"],
    "C": ["G"],
    "D": ["A", "C"],
    "G": [],
}
print("result of BFS: ", bfs("S", "G", graph))
print("result of DFS: ", dfs("S", "G", graph))