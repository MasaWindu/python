# クラス: AED1
# 学籍番号: 224208
# 氏名: 山岸　真人
# 実行環境: Python 3.12.0

# ハッシュ法の実装
# ハッシュ関数: 値を配列サイズで割った余りを使用。
# 衝突回避法: 線形走査法を採用（衝突時に次の空きスロットを探す）。

class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size  # 配列を用意

    def hash_function(self, key):
        return key % self.size

    def insert(self, key):
        index = self.hash_function(key)
        original_index = index

        while self.table[index] is not None:
            if self.table[index] == key:  # 重複するデータは挿入しない
                return
            index = (index + 1) % self.size
            if index == original_index:  # テーブルが満杯の場合
                raise Exception("ハッシュテーブルが満杯です。")

        self.table[index] = key

    def search(self, key):
        index = self.hash_function(key)
        original_index = index

        while self.table[index] is not None:
            if self.table[index] == key:
                return index  # 値が見つかった場合のインデックスを返す
            index = (index + 1) % self.size
            if index == original_index:  # 一周して見つからない場合
                break
        return -1  # 値が見つからない場合は -1 を返す

    def display(self):
        for i, value in enumerate(self.table):
            print(f"Index {i}: {value}")

# メイン部分
if __name__ == "__main__":
    # ハッシュテーブルのサイズを指定
    hash_table_size = 10
    hash_table = HashTable(hash_table_size)

    # ユーザーからデータを入力し挿入
    print("ハッシュテーブルに挿入する値を入力してください (終了するには 'end' と入力):")
    while True:
        user_input = input("値: ")
        if user_input.lower() == 'end':
            break
        try:
            num = int(user_input)
            hash_table.insert(num)
            print(f"値 {num} を挿入しました。")
        except ValueError:
            print("数値を入力してください。")
        except Exception as e:
            print(e)

    # ハッシュテーブルの内容を表示
    print("\nハッシュテーブルの内容:")
    hash_table.display()

    # ユーザーから探索するデータを入力
    print("\nハッシュテーブルで探索する値を入力してください (終了するには 'end' と入力):")
    while True:
        user_input = input("探索値: ")
        if user_input.lower() == 'end':
            break
        try:
            num = int(user_input)
            index = hash_table.search(num)
            if index != -1:
                print(f"値 {num} はハッシュテーブルのインデックス {index} に存在します。")
            else:
                print(f"値 {num} はハッシュテーブルに存在しません。")
        except ValueError:
            print("数値を入力してください。")
