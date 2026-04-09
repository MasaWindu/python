# クラス: AED1
# 学籍番号: 224208
# 氏名: 山岸　真人
# 実行環境: Python 3.12.0

# 線形探索
def linear_search(d, n, x):
    for i in range(n):
        if d[i] == x:
            return i  
    return -1  

# 二分探索
def binary_search(d, n, x):
    left = 0
    right = n - 1

    while left <= right:
        mid = (left + right) // 2

        if d[mid] == x:
            return mid  
        elif d[mid] < x:
            left = mid + 1
        else:
            right = mid - 1

    return -1  


if __name__ == "__main__":
    # テストデータ
    data = [3, 1, 4, 8, 5, 9, 2, 6, 10, 7, 20]
    sorted_data = sorted(data)
    target = 8

    print("線形探索")
    result = linear_search(data, len(data), target)
    if result != -1:
        print(f"値 {target} は配列のインデックス {result} に見つかりました。")
    else:
        print(f"値 {target} は配列に存在しません。")

    print("\n二分探索")
    result = binary_search(sorted_data, len(sorted_data), target)
    if result != -1:
        print(f"値 {target} はソート済み配列のインデックス {result} に見つかりました。")
    else:
        print(f"値 {target} はソート済み配列に存在しません。")
