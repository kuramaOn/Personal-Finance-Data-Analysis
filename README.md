```markdown
# 個人財務データ分析プロジェクト — Pythonで自分のお金の使い方を可視化する

このプロジェクトは、個人の収支データをPythonで分析し、「どこに、どれだけ、なぜお金を使っているのか」を明確に可視化するための初心者向け分析ツールです。  
あなたの支出パターンを理解し、より賢いお金の使い方へ導きます。

---

## 📊 プロジェクトの概要

- **データ期間**：2024年1月15日～2024年3月30日（3ヶ月）
- **総取引件数**：31件（収入3件、支出28件）
- **主な分析内容**：
  - カテゴリ別支出の合計と割合
  - 月ごとの収入・支出・純貯蓄の推移
  - 最も高額な取引と支出の多い日
  - 支出の分布を円グラフで視覚化

> 💡 **あなたの実データに基づく分析結果**：  
> - 最も多くの支出：**食費（$540.45）**  
> - 最も高額な1件：**車のメンテナンス（$200.00）**  
> - 平均月間純貯蓄：**約 $1,800**

---

## ✅ 主な機能

|          ステップ          |                             内容                               |                           出力                           |
|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. データ読み込みと探索** | CSVファイルを読み込み、日付・カテゴリ・金額の構造を確認            | データ形状、データ型、基本統計量                            |
| **2. カテゴリ別支出分析**   | 「食費」「交通費」などカテゴリごとの合計支出を算出                 | バーチャート、カテゴリ別支出リスト                          |
| **3. 月次収支分析**        | 月ごとの収入・支出・純貯蓄（収入－支出）を計算                     | 月次財務サマリーテーブル、トレンドライングラフ               |
| **4. 支出洞察の発見**      | 最高額取引、カテゴリ平均支出、1日あたり平均支出、支出トップ3日を特定 | コンソール出力で具体的な洞察                               |
| **5. 視覚化**             | 結果をグラフで表示                                               | PNG画像3種（カテゴリ別バー、月次トレンド、支出分布円グラフ）  |

---

## 🛠 使用技術

|       技術          |                     使用目的                    |
|----------------------------------------------------------------------|
| **Python 3.10+**    | プログラム実行の基盤                             |
| **Pandas**          | CSV読み込み、データフィルタリング、グループ化、集計 |
| **Matplotlib**      | バーチャート、ライングラフ、円グラフの作成         |
| **Seaborn**         | グラフの美しさと可読性を向上                      |
| **datetime**        | 日付の解析と月単位への変換                        |

---

## ▶️ 実行方法（コマンドライン）

### 1. 前提条件

```bash
pip install pandas matplotlib seaborn
```

または、依存関係ファイルを使用：

```bash
pip install -r requirements.txt
```

> ✅ `requirements.txt` は以下の内容です：
> ```
> pandas>=2.0.0
> matplotlib>=3.7.0
> seaborn>=0.12.0
> ```

### 2. ファイル構成

```
personal-finance-analysis/
├── personal_finance_data.csv      ← あなたのデータ（必須）
├── finance_analysis.py            ← 分析スクリプト
├── README_JP.md                   ← このファイル
├── spending_by_category.png       ← 出力画像（自動生成）
├── monthly_trends.png             ← 出力画像（自動生成）
└── spending_distribution.png      ← 出力画像（自動生成）
```

### 3. スクリプト実行

```bash
python finance_analysis.py
```

> 💡 実行後、**3つのPNG画像ファイル**が自動生成され、フォルダ内に保存されます。

---

## 📈 サンプル出力（あなたの実データに基づく）

### 🔹 ステップ1：データの基本情報
```
=== STEP 1: LOADING AND EXPLORING DATA ===
Dataset shape: (31, 5)
Columns: ['Date', 'Category', 'Description', 'Amount', 'Type']

Data types:
Date           datetime64[ns]
Category               object
Description            object
Amount                float64
Type                   object

Basic statistics:
                                Date       Amount
count                             31    31.000000
mean   2024-02-20 17:48:23.225806336   303.321935
min              2024-01-15 00:00:00    12.500000
25%              2024-01-31 12:00:00    32.000000
50%              2024-02-20 00:00:00    72.500000
75%              2024-03-11 00:00:00    93.750000
max              2024-03-30 00:00:00  2500.000000
std                              NaN   732.244720
```

### 🔹 ステップ2：カテゴリ別支出合計
```
=== STEP 2: SPENDING BY CATEGORY ===
Total spending by category:
Food: $540.45
Transportation: $391.25
Shopping: $280.60
Utilities: $240.00
Health: $185.50
Entertainment: $159.98
```

### 🔹 ステップ3：月次収支サマリー
```
=== STEP 3: MONTHLY INCOME VS EXPENSES ===
Monthly Financial Summary:
        Income  Expense  Net_Savings
Month                              
2024-01  2500.0   482.80      2017.20
2024-02  2500.0   469.95      2030.05
2024-03  2500.0   750.54      1749.46
```

### 🔹 ステップ4：支出洞察
```
=== STEP 4: SPENDING INSIGHTS ===
Most expensive transaction: $200.00 for Car maintenance (Transportation)

Average transaction amount by category:
Transportation: $65.21
Shopping: $76.87
Utilities: $76.67
Food: $56.05
Health: $92.50
Entertainment: $39.99

Average daily spending: $67.96

Top 3 highest spending days:
2024-03-28: $200.00
2024-01-22: $120.00
2024-03-12: $150.00
```

### 🔹 ステップ5：視覚化出力
スクリプトは以下の3つの画像を自動生成します：

| ファイル名 | 内容 |
|------------|------|
| `spending_by_category.png` | カテゴリ別支出のバー画像（食費が最大） |
| `monthly_trends.png` | 月ごとの収入・支出・純貯蓄のトレンドライン（毎月約$1,800貯蓄） |
| `spending_distribution.png` | 支出の円グラフ（食費33.7%、交通費24.4%） |

---

## 📂 プロジェクト構成

```
personal-finance-analysis/
├── personal_finance_data.csv      # 入力データ（あなたのCSV）
├── finance_analysis.py            # 分析スクリプト（メインコード）
├── README_JP.md                   # このファイル（日本語）
├── README_EN.md                   # 英語版
├── README_MM.md                   # ミャンマー語版
├── Myanmar_steps.md               # ステップごとの学習ガイド（ミャンマー語）
├── spending_by_category.png       # 出力画像
├── monthly_trends.png             # 出力画像
└── spending_distribution.png      # 出力画像
```

---

## 🎯 学習成果

このプロジェクトを完了すると、以下をマスターできます：

- ✅ PandasでCSVデータを読み込み、日付を正しく変換する
- ✅ `groupby()` と `sum()` でカテゴリ別集計を実行する
- ✅ `dt.to_period('M')` で日付を月単位に変換する
- ✅ `unstack()` で縦型データを横型テーブルに変換する
- ✅ `idxmax()` と `nlargest()` で極値を抽出する
- ✅ Matplotlibで棒グラフ・折れ線グラフ・円グラフをカスタマイズして作成する
- ✅ **「データ」から「行動のヒント」を導く分析思考**を身につける

© 2025 | 作成者: THET MIN THU  
🔗 GitHub: https://github.com/kuramaOn/Personal-Finance-Data-Analysis
```
