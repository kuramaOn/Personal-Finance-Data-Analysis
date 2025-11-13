# パーソナルファイナンスデータ分析プロジェクト

## 概要説明
このPythonプロジェクトは、個人の財務データを分析して支出パターン、月次トレンド、および金融習慣に関する洞察を提供します。この分析により、ユーザーは自分のお金の使い道を理解し、より良い財務管理の機会を特定することができます。

## 主要機能
- **カテゴリ別支出分析**: 最も多くのお金を消費するカテゴリを特定（例：食費、交通費、娯楽費）
- **月次収入対支出の追跡**: 月間収入と支出を比較して純貯蓄を計算
- **支出洞察の発見**: 最も高額な取引、平均支出パターン、最も支出の多い日を発見
- **視覚的データ表現**: チャートとグラフの作成：
  - カテゴリ別支出を示すバーチャート
  - 月次財務トレンドを追跡するラインプロット
  - 支出分布の割合を表示する円グラフ

## 使用技術
- **Python 3.x**: コアプログラミング言語
- **Pandas**: データ操作と分析
- **Matplotlib**: データ視覚化とプロット作成
- **Seaborn**: 強化された統計視覚化
- **NumPy**: 数値計算サポート

## 実行方法

### 前提条件
1. Python 3.xをインストール
2. 必要なパッケージをインストール：
```bash
pip install pandas matplotlib seaborn numpy
```
またはrequirementsファイルを使用：
```bash
pip install -r requirements.txt
```

### 分析の実行
1. `personal_finance_data.csv`という名前のCSVファイルを同じディレクトリに配置
2. 分析スクリプトを実行：
```bash
python finance_analysis_starter.py
```

### 期待されるCSVデータ形式
`personal_finance_data.csv`には以下の列が含まれている必要があります：
- `Date`: 取引日（YYYY-MM-DD形式）
- `Type`: "Income"または"Expense"
- `Category`: カテゴリ名（例："Food", "Transportation", "Salary", "Entertainment"）
- `Amount`: 取引金額（正の数値）
- `Description`: 取引の簡潔な説明

## サンプル出力

### コンソール出力
```
🔍 Personal Finance Analysis - Beginner Project
==================================================

=== STEP 1: LOADING AND EXPLORING DATA ===
Dataset shape: (150, 5)
Columns: ['Date', 'Type', 'Category', 'Amount', 'Description']

=== STEP 2: SPENDING BY CATEGORY ===
Total spending by category:
Food: $1,250.75
Transportation: $890.50
Entertainment: $456.25
Shopping: $334.80

=== STEP 3: MONTHLY INCOME VS EXPENSES ===
Monthly Financial Summary:
         Expense   Income  Net_Savings
Month                              
2024-01   1890.50  3500.00    1609.50
2024-02   2105.75  3500.00    1394.25

=== STEP 4: SPENDING INSIGHTS ===
Most expensive transaction: $450.00 for Monthly Car Payment (Transportation)
Average daily spending: $67.85
Top 3 highest spending days:
2024-01-15: $523.45
2024-02-03: $489.20
2024-01-28: $445.75
```

### 生成される視覚化
スクリプトは3つのPNGファイルを生成します：
1. **spending_by_category.png**: カテゴリごとの総支出を示すバーチャート
2. **monthly_trends.png**: 時間経過に伴う収入、支出、純貯蓄を比較するラインプロット
3. **spending_distribution.png**: カテゴリ間の支出分布の割合を示す円グラフ

## プロジェクト構造
```
personal-finance-analysis/
├── finance_analysis_starter.py    # メイン分析スクリプト
├── personal_finance_data.csv      # あなたの財務データ（含まれていません）
├── requirements.txt               # Python依存関係
├── spending_by_category.png       # 生成される視覚化
├── monthly_trends.png            # 生成される視覚化
└── spending_distribution.png     # 生成される視覚化
```

## 学習成果
このプロジェクトを完了すると、以下を理解できるようになります：
- PandasでCSVデータを読み込み、探索する方法
- データフィルタリングとグループ化技術
- 意味のある財務メトリクスと計算の作成
- Matplotlibでのデータ視覚化のベストプラクティス
- 基本的な財務分析と解釈

## 次のステップ
- 予算機能を含むように分析を拡張
- 将来の支出のための予測モデリングを追加
- データ検証とエラーハンドリングの実装
- PlotlyまたはStreamlitでインタラクティブダッシュボードを作成

© 2025 | By [THET MIN THU]