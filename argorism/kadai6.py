# クラス: AED1
# 学籍番号: 224208
# 氏名: 山岸　真人
# 実行環境: Python 3.12.0

# クイックソートの実装
def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]  # ピボットを配列の中央値に設定
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)

# メイン部分
if __name__ == "__main__":
    data = [64, 34, 25, 12, 22, 11, 90]

    print("元の配列:")
    print(data)

    # クイックソート
    quick_sorted = quick_sort(data)
    print("\nクイックソートでソート済みの配列:")
    print(quick_sorted)
