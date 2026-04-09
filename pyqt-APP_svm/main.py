from PyQt5.QtWidgets import QApplication, QLabel, QWidget, QVBoxLayout
from svm import SVMClassifier, update_display  # svm.pyからクラスと関数をインポート
import numpy as np
import sys

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('SVM Classification and Display')

        # レイアウトとラベルの設定
        self.layout = QVBoxLayout()
        self.label = QLabel('分類結果がここに表示されます')
        self.layout.addWidget(self.label)
        self.setLayout(self.layout)

        # SVM分類器のインスタンス作成とモデルの訓練
        self.svm_classifier = SVMClassifier('data.csv')
        self.svm_classifier.train_svm()

        # ここでリアルタイムのデータを取得するコードを実装
        # 仮にリアルタイムのデータが抵抗値と微分値として配列で渡されると仮定
        real_time_data = np.array([300, 0.1])  # ダミーデータ

        # データを分類し、結果に応じた画像を表示
        self.update_classification(real_time_data)

    def update_classification(self, data):
        # SVMでデータを分類
        prediction = self.svm_classifier.classify(data)

        # 結果に応じて画像を更新
        update_display(prediction, self.label)

if __name__ == '__main__':
    app = QApplication(sys.argv)

    # メインウィンドウの表示
    window = MainWindow()
    window.show()

    # PyQtのイベントループを実行
    sys.exit(app.exec_())