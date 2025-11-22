import networkx as nx
import matplotlib.pyplot as plt
import time
import random

graph = {
    1: [2, 4, 5],
    2: [1, 3, 6],
    3: [2, 4, 7],
    4: [1, 3, 8, 5],
    5: [1, 6, 8, 4],
    6: [2, 5, 7],
    7: [3, 6, 8],
    8: [4, 5, 7]
}


named_colors = [
    ("Đỏ", "red"),
    ("Xanh dương", "dodgerblue"),
    ("Xanh lá", "limegreen"),
    ("Vàng", "gold"),
    ("Tím", "violet"),
    ("Cam", "orange"),
    ("Hồng", "hotpink"),
    ("Nâu", "saddlebrown"),
    ("Xanh ngọc", "cyan"),
    ("Xám", "gray")
]

coloring = {}

pos = {
    1: (0, 1.5),
    2: (1.5, 0.5),
    3: (1.0, -1.5),
    4: (-1.0, -1.5),
    5: (0, 0.5),
    6: (1.0, 0),
    7: (0, -0.5),
    8: (-1.0, 0)
}

def is_safe(node, color_name):
    for neighbor in graph[node]:
        if neighbor in coloring and coloring[neighbor][1] == color_name:
            return False
    return True

def draw_graph(G, highlight_node=None, highlight_color=None):
    plt.cla() 
    node_colors = []
    for node in G.nodes():
        if node == highlight_node:
            node_colors.append(highlight_color)
        elif node in coloring:
            node_colors.append(coloring[node][1])
        else:
            node_colors.append("lightgray")

    nx.draw(G, pos, with_labels=True, node_color=node_colors, node_size=850,
            font_size=13, font_color="white", edge_color="black", width=2)
    plt.pause(0.4)

# --- Thuật toán quay lui ---
def backtrack(node, G):
    if node > len(graph):
        return True

    random.shuffle(named_colors)
    for color_vn, color_en in named_colors:
        print(f" Thử tô đỉnh {node} bằng màu {color_vn} ({color_en})...")
        if is_safe(node, color_en):
            coloring[node] = (color_vn, color_en)
            print(f"Thành công: Node {node} = {color_vn}")
            draw_graph(G, highlight_node=node, highlight_color=color_en)
            time.sleep(0.3)

            if backtrack(node + 1, G):
                return True

            # --- Quay lui ---
            print(f" Quay lui: Gỡ màu đỉnh {node}")
            del coloring[node]
            draw_graph(G)
            time.sleep(0.3)

    return False


plt.figure(figsize=(7, 7))
G = nx.Graph(graph)

draw_graph(G)
backtrack(1, G)
draw_graph(G)

plt.show()