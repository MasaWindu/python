# クラス: AED1
# 学籍番号: 224208
# 氏名: 山岸　真人
# 実行環境: Python 3.12.0

# 選択法の実装
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

# 挿入法の実装
def insertion_sort(arr):
    n = len(arr)
    sorted_arr = arr[:]
    for i in range(1, n):
        key = sorted_arr[i]
        j = i - 1
        while j >= 0 and key < sorted_arr[j]:
            sorted_arr[j + 1] = sorted_arr[j]
            j -= 1
        sorted_arr[j + 1] = key
    return sorted_arr

# シェルソートの実装
def shell_sort(arr):
    n = len(arr)
    gap = n // 2  # 初期ギャップを配列の半分に設定

    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = temp
        gap //= 2  # ギャップを半分に
    return arr

# メイン部分
if __name__ == "__main__":
    data = [64, 34, 25, 12, 22, 11, 90]

    print("元の配列:")
    print(data)

    # 選択法
    selection_sorted = selection_sort(data[:])
    print("\n選択法でソート済みの配列:")
    print(selection_sorted)

    # 挿入法
    insertion_sorted = insertion_sort(data[:])
    print("\n挿入法でソート済みの配列:")
    print(insertion_sorted)

    # シェルソート
    shell_sorted = shell_sort(data[:])
    print("\nシェルソートでソート済みの配列:")
    print(shell_sorted)
