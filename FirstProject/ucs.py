import heapq

def ucs_verbose(start, goal, graph):
    pq = [(0, start, [start])]  # (chi phí, node, path)
    visited = {}
    
    step = 0
    while pq:
        step += 1
        g, node, path = heapq.heappop(pq)
        print(f"Step {step}: Pop node '{node}' with cost {g}, path {path}")
        
        if node == goal:
            print(f"Goal '{goal}' reached with path {path} and cost {g}")
            return path, g

        if node in visited and visited[node] <= g:
            print(f"  Node '{node}' already visited with lower cost {visited[node]}. Skip.")
            continue
        visited[node] = g
        
        for neigh, w in graph[node]:
            heapq.heappush(pq, (g + w, neigh, path + [neigh]))
            print(f"  Push neighbor '{neigh}' with new cost {g + w}, path {path + [neigh]}")
        
        print(f"  Current visited: {visited}")
        print(f"  Current queue: {[ (cost,n) for cost,n,p in pq ]}\n")
    
    return None

graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('D', 1), ('E', 3)],
    'C': [('F', 5)],
    'D': [('G', 2)],
    'E': [('G', 1)],
    'F': [('G', 2)],
    'G': []
}

path, cost = ucs_verbose("A", "G", graph)
print("\nResult:")
print("Path:", path)
print("Total cost:", cost)
