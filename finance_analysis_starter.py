# Personal Finance Data Analysis - Beginner Project
# This script analyzes personal spending and income patterns

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# Set style for prettier plots
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

def load_and_explore_data():
    """Load the CSV file and explore basic information about the dataset"""
    print("=== STEP 1: LOADING AND EXPLORING DATA ===")
    
    # Load the data
    df = pd.read_csv('personal_finance_data.csv')
    
    # Convert Date column to datetime
    df['Date'] = pd.to_datetime(df['Date'])
    
    # Display basic information
    print(f"Dataset shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    print("\nFirst 5 rows:")
    print(df.head())
    
    print("\nData types:")
    print(df.dtypes)
    
    print("\nBasic statistics:")
    print(df.describe())
    
    return df

def analyze_spending_by_category(df):
    """Analyze spending patterns by category"""
    print("\n=== STEP 2: SPENDING BY CATEGORY ===")
    
    # Filter only expenses
    expenses = df[df['Type'] == 'Expense'].copy()
    
    # Group by category and calculate total spending
    spending_by_category = expenses.groupby('Category')['Amount'].sum().sort_values(ascending=False)
    
    print("Total spending by category:")
    for category, amount in spending_by_category.items():
        print(f"{category}: ${amount:.2f}")
    
    # Create a bar chart
    plt.figure(figsize=(10, 6))
    spending_by_category.plot(kind='bar')
    plt.title('Total Spending by Category')
    plt.xlabel('Category')
    plt.ylabel('Amount ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('spending_by_category.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return spending_by_category

def analyze_monthly_trends(df):
    """Analyze income vs expenses by month"""
    print("\n=== STEP 3: MONTHLY INCOME VS EXPENSES ===")
    
    # Add month column
    df['Month'] = df['Date'].dt.to_period('M')
    
    # Calculate monthly income and expenses
    monthly_summary = df.groupby(['Month', 'Type'])['Amount'].sum().unstack(fill_value=0)
    
    # Calculate net savings (Income - Expenses)
    monthly_summary['Net_Savings'] = monthly_summary['Income'] - monthly_summary['Expense']
    
    print("Monthly Financial Summary:")
    print(monthly_summary)
    
    # Create a line plot
    plt.figure(figsize=(12, 6))
    months = [str(month) for month in monthly_summary.index]
    
    plt.plot(months, monthly_summary['Income'], marker='o', label='Income', linewidth=2)
    plt.plot(months, monthly_summary['Expense'], marker='s', label='Expenses', linewidth=2)
    plt.plot(months, monthly_summary['Net_Savings'], marker='^', label='Net Savings', linewidth=2)
    
    plt.title('Monthly Income vs Expenses Trend')
    plt.xlabel('Month')
    plt.ylabel('Amount ($)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('monthly_trends.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return monthly_summary

def find_spending_insights(df):
    """Find interesting insights about spending patterns"""
    print("\n=== STEP 4: SPENDING INSIGHTS ===")
    
    expenses = df[df['Type'] == 'Expense'].copy()
    
    # Most expensive single transaction
    most_expensive = expenses.loc[expenses['Amount'].idxmax()]
    print(f"Most expensive transaction: ${most_expensive['Amount']:.2f} for {most_expensive['Description']} ({most_expensive['Category']})")
    
    # Average transaction by category
    avg_by_category = expenses.groupby('Category')['Amount'].mean().sort_values(ascending=False)
    print(f"\nAverage transaction amount by category:")
    for category, avg in avg_by_category.items():
        print(f"{category}: ${avg:.2f}")
    
    # Daily spending average
    daily_spending = expenses.groupby('Date')['Amount'].sum()
    avg_daily_spending = daily_spending.mean()
    print(f"\nAverage daily spending: ${avg_daily_spending:.2f}")
    
    # Find days with highest spending
    top_spending_days = daily_spending.nlargest(3)
    print(f"\nTop 3 highest spending days:")
    for date, amount in top_spending_days.items():
        print(f"{date.strftime('%Y-%m-%d')}: ${amount:.2f}")

def create_spending_pie_chart(df):
    """Create a pie chart showing spending distribution"""
    print("\n=== STEP 5: SPENDING DISTRIBUTION PIE CHART ===")
    
    expenses = df[df['Type'] == 'Expense'].copy()
    spending_by_category = expenses.groupby('Category')['Amount'].sum()
    
    plt.figure(figsize=(10, 8))
    plt.pie(spending_by_category.values, labels=spending_by_category.index, autopct='%1.1f%%', startangle=90)
    plt.title('Spending Distribution by Category')
    plt.axis('equal')
    plt.tight_layout()
    plt.savefig('spending_distribution.png', dpi=300, bbox_inches='tight')
    plt.show()

def main():
    """Main function to run the complete analysis"""
    print("🔍 Personal Finance Analysis - Beginner Project")
    print("="*50)
    
    # Step 1: Load and explore data
    df = load_and_explore_data()
    
    # Step 2: Analyze spending by category
    spending_by_category = analyze_spending_by_category(df)
    
    # Step 3: Analyze monthly trends
    monthly_summary = analyze_monthly_trends(df)
    
    # Step 4: Find insights
    find_spending_insights(df)
    
    # Step 5: Create pie chart
    create_spending_pie_chart(df)
    
    print("\n🎉 Analysis Complete!")
    print("Check the generated PNG files for visualizations:")
    print("- spending_by_category.png")
    print("- monthly_trends.png") 
    print("- spending_distribution.png")

if __name__ == "__main__":
    main()