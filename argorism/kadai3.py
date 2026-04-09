# クラス: AED1
# 学籍番号: 224208
# 氏名: 山岸　真人
# 実行環境: Python 3.12.0

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if self.root is None:
            self.root = TreeNode(value)
        else:
            self._insert(self.root, value)

    def _insert(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = TreeNode(value)
            else:
                self._insert(node.left, value)
        elif value > node.value:
            if node.right is None:
                node.right = TreeNode(value)
            else:
                self._insert(node.right, value)

    def search(self, value):
        return self._search(self.root, value)

    def _search(self, node, value):
        if node is None:
            return False
        if value == node.value:
            return True
        elif value < node.value:
            return self._search(node.left, value)
        else:
            return self._search(node.right, value)

if __name__ == "__main__":
    bst = BinarySearchTree()

    # データ挿入
    data = [50, 30, 20, 40, 70, 60, 80]
    for num in data:
        bst.insert(num)

    # 特定の値を探索
    target = 40
    if bst.search(target):
        print(f"値 {target} が二分探索木に見つかりました。")
    else:
        print(f"値 {target} は二分探索木に存在しません。")

    target = 90
    if bst.search(target):
        print(f"値 {target} が二分探索木に見つかりました。")
    else:
        print(f"値 {target} は二分探索木に存在しません。")
