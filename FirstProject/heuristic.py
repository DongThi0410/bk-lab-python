import heapq

def a_star(graph, start, goal, h):
    open_set = []
    heapq.heappush(open_set, (0, start))
    came_from = {}
    g_score = {start: 0}
    f_score = {start: h[start]}

    while open_set:
        _, current = heapq.heappop(open_set)

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            path.reverse()
            return path, g_score[goal]

        for neighbor, cost in graph.get(current, []):
            tentative_g = g_score[current] + cost
            if tentative_g < g_score.get(neighbor, float('inf')):
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f_score[neighbor] = tentative_g + h[neighbor]
                heapq.heappush(open_set, (f_score[neighbor], neighbor))

    return None, float('inf')

if __name__ == "__main__":
    graph = {
        1: [(2, 4), (3, 5), (4, 2), (5, 8)],
        3: [(5, 3)],
        4: [(2, 1), (6, 4)],
        5: [(6, 1)],
    }

    h = {1:0, 2:0, 3:0, 4:0, 5:0, 6:0, 7:0}

    start, goal = 1, 6
    path, cost = a_star(graph, start, goal, h)

    if path:
        print(f"Shortest way  {start} đến {goal}: {path}")
        print(f"Total cost = {cost}")
    else:
        print("Không tìm được đường đi hợp lệ.")