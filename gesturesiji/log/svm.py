import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
import os

# CSVファイルのパス
csv_file_path = 'svm4.csv'  # ここに生成されたCSVファイル名を入れる

# データを読み込む（スペースを含む列名に対応）
data = pd.read_csv(csv_file_path, delimiter=',', quotechar='"')

# 'waiting'クラスを除外
data = data[data['Action'] != 'waiting']

# 各クラスのデータ数を300に制限（学習データ用）
balanced_data = data.groupby('Action').apply(lambda x: x.sample(n=min(1000, len(x)), random_state=42)).reset_index(drop=True)

# 特徴量とラベルを設定
features = balanced_data[["Thumb", "Index", "Middle", "Ring", "Pinky", 
                          "Thumb_Derivative", "Index_Derivative", "Middle_Derivative", 
                          "Ring_Derivative", "Pinky_Derivative"]]
labels = balanced_data["Action"]

# 訓練データとテストデータに分割する（テストデータも各クラス100に制限）
X_train, X_temp, y_train, y_temp = train_test_split(features, labels, test_size=0.4, random_state=42)
test_data = pd.concat([X_temp, y_temp], axis=1).groupby('Action').apply(lambda x: x.sample(n=min(100, len(x)), random_state=42)).reset_index(drop=True)
X_test = test_data[features.columns]
y_test = test_data['Action']

# 訓練データの確認
print("Training data class counts:")
print(y_train.value_counts().sort_index())

# テストデータの確認
print("\nTest data class counts:")
print(y_test.value_counts().sort_index())

# 標準化
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# SVMのトレーニング
svm_model = SVC(kernel='linear')
svm_model.fit(X_train, y_train)

# RandomForestのトレーニング
rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)

# 予測
y_pred_svm = svm_model.predict(X_test)
y_pred_rf = rf_model.predict(X_test)

# 精度の評価
print("\nSVM Classification Report:")
print(classification_report(y_test, y_pred_svm))
print("SVM Accuracy:", accuracy_score(y_test, y_pred_svm))

print("\nRandom Forest Classification Report:")
print(classification_report(y_test, y_pred_rf))
print("Random Forest Accuracy:", accuracy_score(y_test, y_pred_rf))

# 混同行列を計算
labels_order = [str(i) for i in range(11)]  # ラベルの順番を0-10に固定
conf_matrix_svm = confusion_matrix(y_test, y_pred_svm, labels=labels_order)
conf_matrix_rf = confusion_matrix(y_test, y_pred_rf, labels=labels_order)

# 混同行列をCSV形式で保存する関数
def save_confusion_matrix_to_csv(conf_matrix, filename, labels_order):
    df_cm = pd.DataFrame(conf_matrix, index=[f"True_{label}" for label in labels_order], 
                         columns=[f"Pred_{label}" for label in labels_order])
    df_cm.to_csv(filename, index=True)

# 保存先フォルダの作成
output_folder = 'confusion_matrices'
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# 混同行列をCSV形式で保存
save_confusion_matrix_to_csv(conf_matrix_svm, os.path.join(output_folder, 'confusion_matrix_svm.csv'), labels_order)
save_confusion_matrix_to_csv(conf_matrix_rf, os.path.join(output_folder, 'confusion_matrix_rf.csv'), labels_order)

# 混同行列を1つの図に並べてプロット
fig, axes = plt.subplots(1, 2, figsize=(18, 8))

# SVMの混同行列をプロット
sns.heatmap(conf_matrix_svm, annot=True, fmt="d", cmap="Blues", 
            xticklabels=labels_order, yticklabels=labels_order, ax=axes[0])
axes[0].set_title("Confusion Matrix: SVM (without 'waiting')")
axes[0].set_xlabel("Predicted Label")
axes[0].set_ylabel("True Label")

# Random Forestの混同行列をプロット
sns.heatmap(conf_matrix_rf, annot=True, fmt="d", cmap="Blues", 
            xticklabels=labels_order, yticklabels=labels_order, ax=axes[1])
axes[1].set_title("Confusion Matrix: Random Forest (without 'waiting')")
axes[1].set_xlabel("Predicted Label")
axes[1].set_ylabel("True Label")

plt.tight_layout()
plt.show()

print("\nConfusion matrices saved as CSV in 'confusion_matrices' folder.")
