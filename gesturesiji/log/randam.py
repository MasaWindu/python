import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

# CSVデータを読み込む
data = pd.read_csv('svm.csv')

# 'waiting' を除外した 'mage' と 'nobashi' のデータのみを使用
filtered_data = data[data['Action'].isin(['mage', 'nobashi'])]

# 曲げ・伸ばしの判別（Action列）をエンコードする（'mage' = 0, 'nobashi' = 1）
label_encoder = LabelEncoder()
filtered_data['Action_Encoded'] = label_encoder.fit_transform(filtered_data['Action'])

# サンプル数を500に固定
sample_size = 500

# 'mage' と 'nobashi' からそれぞれ500点ずつランダムに抽出
mage_data = filtered_data[filtered_data['Action'] == 'mage'].sample(n=sample_size, random_state=42)
nobashi_data = filtered_data[filtered_data['Action'] == 'nobashi'].sample(n=sample_size, random_state=42)

# 'mage' と 'nobashi' のデータを結合
sampled_data = pd.concat([mage_data, nobashi_data])
print(f"サンプルデータの行数: {len(sampled_data)}")

# 標準化のためのスケーラーを作成
scaler = StandardScaler()

# ランダムフォレストとロジスティック回帰を試す関数
# ランダムフォレストとロジスティック回帰を試す関数
def train_model_for_finger(finger, derivative, data, label_encoder, model):
    # 特徴量として指の抵抗値と微分値を使用する
    X = data[[finger, derivative]]
    
    # データを標準化
    X_scaled = scaler.fit_transform(X)
    
    # ラベルとして曲げか伸ばしかをエンコードした列を使用
    y = data['Action_Encoded']
    
    # 'mage' と 'nobashi' それぞれから100点をテストデータに抽出
    mage_test_data = data[data['Action'] == 'mage'].sample(n=100, random_state=42)
    nobashi_test_data = data[data['Action'] == 'nobashi'].sample(n=100, random_state=42)
    
    # テストデータを結合
    test_data = pd.concat([mage_test_data, nobashi_test_data])
    
    # 訓練データはテストデータに含まれないもの
    train_data = data.drop(test_data.index)
    
    # 訓練データとテストデータをそれぞれ分ける
    X_train = scaler.fit_transform(train_data[[finger, derivative]])
    X_test = scaler.transform(test_data[[finger, derivative]])
    y_train = train_data['Action_Encoded']
    y_test = test_data['Action_Encoded']
    
    # モデルを学習させる
    model.fit(X_train, y_train)
    
    # テストデータで予測を行う
    y_pred = model.predict(X_test)
    
    # 'mage' と 'nobashi' のみを対象に分類レポートを表示する
    report = classification_report(y_test, y_pred, target_names=['mage', 'nobashi'], labels=[0, 1])
    print(f"{finger}の分類結果（{model.__class__.__name__}）:\n", report)

# ランダムフォレストモデル
rf_model = RandomForestClassifier(random_state=42)

# ロジスティック回帰モデル
lr_model = LogisticRegression(random_state=42)

# 人差し指に対してランダムフォレストとロジスティック回帰を試す
train_model_for_finger('Index', 'Index_Derivative', sampled_data, label_encoder, rf_model)
train_model_for_finger('Index', 'Index_Derivative', sampled_data, label_encoder, lr_model)

# 中指に対してランダムフォレストとロジスティック回帰を試す
train_model_for_finger('Middle', 'Middle_Derivative', sampled_data, label_encoder, rf_model)
train_model_for_finger('Middle', 'Middle_Derivative', sampled_data, label_encoder, lr_model)

# 薬指に対してランダムフォレストとロジスティック回帰を試す
train_model_for_finger('Ring', 'Ring_Derivative', sampled_data, label_encoder, rf_model)
train_model_for_finger('Ring', 'Ring_Derivative', sampled_data, label_encoder, lr_model)

# 小指に対してランダムフォレストとロジスティック回帰を試す
train_model_for_finger('Pinky', 'Pinky_Derivative', sampled_data, label_encoder, rf_model)
train_model_for_finger('Pinky', 'Pinky_Derivative', sampled_data, label_encoder, lr_model)
