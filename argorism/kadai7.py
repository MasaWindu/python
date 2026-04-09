# クラス: AED1
# 学籍番号: 224208
# 氏名: 山岸　真人
# 実行環境: Python 3.12.0
# 選択した表現方法: 隣接リスト
# 実装した探索方法: 幅優先探索, 深さ優先探索

from collections import deque
import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# グラフの隣接リスト表現
graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 5, 6],
    3: [1],
    4: [1],
    5: [2],
    6: [2]
}

# グラフの可視化用設定
def draw_graph_animation(graph, visited_order):
    G = nx.Graph()
    for node, neighbors in graph.items():
        for neighbor in neighbors:
            G.add_edge(node, neighbor)

    pos = nx.spring_layout(G)

    fig, ax = plt.subplots(figsize=(8, 6))

    def update(frame):
        ax.clear()
        visited_nodes = visited_order[:frame + 1]
        node_colors = ["red" if node in visited_nodes else "lightblue" for node in G.nodes()]
        nx.draw(G, pos, with_labels=True, node_color=node_colors, node_size=2000, font_size=15, font_weight='bold')
        

    ani = FuncAnimation(fig, update, frames=len(visited_order), interval=1000, repeat=False)
    plt.show()

# 幅優先探索 (Breadth-First Search)
def bfs(graph, start):
    visited = set()
    queue = deque([start])
    visited_order = []

    print("幅優先探索の順序:")
    while queue:
        node = queue.popleft()
        if node not in visited:
            print(f"ノード {node} を訪問")
            visited.add(node)
            visited_order.append(node)
            queue.extend(neighbor for neighbor in graph[node] if neighbor not in visited)

    draw_graph_animation(graph, visited_order)

# 深さ優先探索 (Depth-First Search)
def dfs(graph, start):
    visited = set()
    visited_order = []

    def dfs_recursive(node):
        if node not in visited:
            print(f"ノード {node} を訪問")
            visited.add(node)
            visited_order.append(node)
            for neighbor in graph[node]:
                dfs_recursive(neighbor)

    dfs_recursive(start)
    draw_graph_animation(graph, visited_order)

# メイン部分
if __name__ == "__main__":
    print("グラフ構造:")
    for node, neighbors in graph.items():
        print(f"ノード {node}: {neighbors}")

    # 幅優先探索
    print("\n--- 幅優先探索 ---")
    bfs(graph, start=0)

    # 深さ優先探索
    print("\n--- 深さ優先探索 ---")
    dfs(graph, start=0)
