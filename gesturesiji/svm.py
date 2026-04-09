import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, accuracy_score
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier

# CSVファイルのパス
csv_file_path = '2024-10-23_18-07-14.csv'  # ここに生成されたCSVファイル名を入れる

# データを読み込む（スペースを含む列名に対応）
data = pd.read_csv(csv_file_path, delimiter=',', quotechar='"')

# 各アクションのデータ数をカウント
action_counts = data['Action'].value_counts().sort_index()

# 結果を表示
import ace_tools as tools
tools.display_dataframe_to_user(name="Action Counts", dataframe=action_counts.reset_index().rename(columns={'index': 'Action', 'Action': 'Count'}))

# 特徴量とラベルを設定
features = data[["Thumb", "Index", "Middle", "Ring", "Pinky", 
                 "Thumb_Derivative", "Index_Derivative", "Middle_Derivative", 
                 "Ring_Derivative", "Pinky_Derivative"]]
labels = data["Action"]

# 訓練データとテストデータに分割する
X_train, X_test, y_train, y_test = train_test_split(features, labels, test_size=0.3, random_state=42)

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
print("SVM Classification Report:")
print(classification_report(y_test, y_pred_svm))
print("SVM Accuracy:", accuracy_score(y_test, y_pred_svm))

print("\nRandom Forest Classification Report:")
print(classification_report(y_test, y_pred_rf))
print("Random Forest Accuracy:", accuracy_score(y_test, y_pred_rf))
