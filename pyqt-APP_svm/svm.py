import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
import joblib
import numpy as np
from PyQt5.QtWidgets import QLabel
from PyQt5.QtGui import QPixmap  # 修正箇所
import sys

class SVMClassifier:
    def __init__(self, data_file='data.csv'):
        self.data_file = data_file
        self.model = None
        self.load_data()
    
    def load_data(self):
        # CSVデータの読み込み
        data = pd.read_csv(self.data_file)
        
        # ラベルが最初の列、抵抗値と微分値がその後の列であると仮定
        y = data.iloc[:, 0].values   # ラベル
        X = data.iloc[:, 1:].values  # 特徴量（抵抗値と微分値）
        
        # データを訓練用とテスト用に分割
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(X, y, test_size=0.2)
    
    def train_svm(self):
        # SVM分類器の訓練
        self.model = SVC(kernel='linear', probability=True)
        self.model.fit(self.X_train, self.y_train)
        # モデルを保存
        joblib.dump(self.model, 'svm_model.pkl')
    
    def classify(self, input_data):
        # 保存されたモデルがロードされていない場合はロードする
        if self.model is None:
            self.model = joblib.load('svm_model.pkl')
        
        # 入力データが1つの場合は形を調整
        if len(input_data.shape) == 1:
            input_data = input_data.reshape(1, -1)
        
        # 判別を実行
        prediction = self.model.predict(input_data)
        return prediction[0]

def update_display(prediction, label_widget):
    if prediction == 1:  # "伸ばし"
        pixmap = QPixmap('nobashi.jpg')
    else:  # "曲げ"
        pixmap = QPixmap('mage.jpg')
    
    label_widget.setPixmap(pixmap)

if __name__ == "__main__":
    # PyQtを使ったリアルタイムデータ表示
    from PyQt5.QtWidgets import QApplication, QLabel, QWidget, QVBoxLayout

    app = QApplication(sys.argv)
    
    # SVM分類器のインスタンス化
    svm = SVMClassifier('data.csv')
    svm.train_svm()  # モデルを訓練
    
    # リアルタイムのデータ入力の例（ここを実際のセンサーデータに置き換える）
    # 抵抗値と微分値を持つ2つのデータ
    real_time_data = np.array([300, 0.1])  # ダミーの入力データ
    
    # 判別を実行
    prediction = svm.classify(real_time_data)
    
    # PyQtで画像を表示するためのGUI
    window = QWidget()
    window.setWindowTitle('SVM Classification Display')
    
    layout = QVBoxLayout()
    label = QLabel()
    update_display(prediction, label)
    
    layout.addWidget(label)
    window.setLayout(layout)
    
    window.show()
    sys.exit(app.exec_())
