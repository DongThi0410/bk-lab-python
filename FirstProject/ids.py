graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": [],
    "F": []
}
def dls(node, goal, graph, limit, p):
    if node == goal:
        return p
    if limit <= 0:
        return None
    for neigh in graph[node]:
        if neigh not in p:
            res = dls(neigh, goal, graph, limit-1, p +[neigh])
            if res: 
                return res
    return None
    
def ids(start, goal, graph):
    depth = 0
    while True:
        res = dls(start, goal, graph, depth, [start])
        if res:
            return res
        depth += 1

print(ids("A", "F", graph))