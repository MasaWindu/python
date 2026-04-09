# クラス: AED1
# 学籍番号: 224208
# 氏名: 山岸　真人
# 実行環境: Python 3.12.0
# 実装したアルゴリズム: 単一出発点問題 (Dijkstra法)

import heapq

# Dijkstra法の実装
def dijkstra(graph, start):
    n = len(graph)
    distances = [float('inf')] * n
    distances[start] = 0
    priority_queue = [(0, start)]  # (距離, ノード)

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in enumerate(graph[current_node]):
            if weight != 0:  # 0は接続なしを意味する
                distance = current_distance + weight
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    heapq.heappush(priority_queue, (distance, neighbor))

    return distances

# グラフの隣接行列表現
graph = [
    [0, 4, 0, 0, 0, 0, 0, 8, 0],
    [4, 0, 8, 0, 0, 0, 0, 11, 0],
    [0, 8, 0, 7, 0, 4, 0, 0, 2],
    [0, 0, 7, 0, 9, 14, 0, 0, 0],
    [0, 0, 0, 9, 0, 10, 0, 0, 0],
    [0, 0, 4, 14, 10, 0, 2, 0, 0],
    [0, 0, 0, 0, 0, 2, 0, 1, 6],
    [8, 11, 0, 0, 0, 0, 1, 0, 7],
    [0, 0, 2, 0, 0, 0, 6, 7, 0]
]

# メイン部分
if __name__ == "__main__":
    start_node = 0
    print(f"出発点: ノード {start_node}")
    distances = dijkstra(graph, start_node)

    print("\nノード {出発点} から各ノードへの最短距離:")
    for node, distance in enumerate(distances):
        print(f"ノード {start_node} -> ノード {node}: 距離 {distance}")
