# Personal Finance Data Analysis Project

## Description
This Python project analyzes personal finance data to provide insights into spending patterns, monthly trends, and financial habits. The analysis helps users understand where their money goes and identify opportunities for better financial management.

## Key Features
- **Spending by Category Analysis**: Identifies which categories consume the most money (e.g., Food, Transportation, Entertainment)
- **Monthly Income vs Expenses Tracking**: Compares monthly income against expenses to calculate net savings
- **Spending Insights Discovery**: Finds the most expensive transactions, average spending patterns, and highest spending days
- **Visual Data Representations**: Creates charts and graphs including:
  - Bar charts showing spending by category
  - Line plots tracking monthly financial trends
  - Pie charts displaying spending distribution percentages

## Technologies Used
- **Python 3.x**: Core programming language
- **Pandas**: Data manipulation and analysis
- **Matplotlib**: Data visualization and plotting
- **Seaborn**: Enhanced statistical visualizations
- **NumPy**: Numerical computing support

## How to Run

### Prerequisites
1. Install Python 3.x
2. Install required packages:
```bash
pip install pandas matplotlib seaborn numpy
```
Or use the requirements file:
```bash
pip install -r requirements.txt
```

### Running the Analysis
1. Ensure your CSV file named `personal_finance_data.csv` is in the same directory
2. Run the analysis script:
```bash
python finance_analysis_starter.py
```

### Expected CSV Data Format
Your `personal_finance_data.csv` should contain the following columns:
- `Date`: Transaction date (YYYY-MM-DD format)
- `Type`: "Income" or "Expense"
- `Category`: Category name (e.g., "Food", "Transportation", "Salary", "Entertainment")
- `Amount`: Transaction amount (positive numbers)
- `Description`: Brief description of the transaction

## Example Output

### Console Output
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

### Generated Visualizations
The script generates three PNG files:
1. **spending_by_category.png**: Bar chart showing total spending per category
2. **monthly_trends.png**: Line plot comparing income, expenses, and net savings over time
3. **spending_distribution.png**: Pie chart showing percentage distribution of spending across categories

## Project Structure
```
personal-finance-analysis/
├── finance_analysis_starter.py    # Main analysis script
├── personal_finance_data.csv      # Your financial data (not included)
├── requirements.txt               # Python dependencies
├── spending_by_category.png       # Generated visualization
├── monthly_trends.png            # Generated visualization
└── spending_distribution.png     # Generated visualization
```

## Learning Outcomes
After completing this project, you will understand:
- How to load and explore CSV data with Pandas
- Data filtering and grouping techniques
- Creating meaningful financial metrics and calculations
- Data visualization best practices with Matplotlib
- Basic financial analysis and interpretation

## Next Steps
- Extend the analysis to include budgeting features
- Add predictive modeling for future expenses
- Implement data validation and error handling
- Create interactive dashboards with Plotly or Streamlit

© 2025 | By [THET MIN THU]