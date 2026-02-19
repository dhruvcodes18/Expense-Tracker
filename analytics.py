import pandas as pd
from database import ExpenseDatabase

class ExpenseAnalytics:
    def __init__(self):
        """Initialize analytics with database"""
        self.db = ExpenseDatabase()
    
    def get_dataframe(self):
        """Load all expenses into a Pandas DataFrame"""
        expenses = self.db.get_all_expenses()
        
        if not expenses:
            return pd.DataFrame()
        
        # Convert to DataFrame
        df = pd.DataFrame(expenses, columns=['id', 'date', 'category', 'description', 'amount'])
        df['date'] = pd.to_datetime(df['date'])
        
        return df
    
    def monthly_summary(self, year, month):
        """Generate monthly summary report"""
        df = self.get_dataframe()
        
        if df.empty:
            print("No data available!")
            return
        
        # Filter by month
        df_month = df[(df['date'].dt.year == year) & (df['date'].dt.month == month)]
        
        if df_month.empty:
            print(f"No expenses for {year}-{month:02d}")
            return
        
        print(f"\n--- Monthly Summary: {year}-{month:02d} ---")
        print(f"Total Expenses: ₹{df_month['amount'].sum():.2f}")
        print(f"Number of Transactions: {len(df_month)}")
        print(f"Average Transaction: ₹{df_month['amount'].mean():.2f}")
        print(f"Highest Expense: ₹{df_month['amount'].max():.2f}")
        print(f"Lowest Expense: ₹{df_month['amount'].min():.2f}")
    
    def category_analysis(self):
        """Analyze spending by category"""
        df = self.get_dataframe()
        
        if df.empty:
            print("No data available!")
            return
        
        # Group by category
        category_summary = df.groupby('category')['amount'].agg(['sum', 'count', 'mean'])
        category_summary = category_summary.sort_values('sum', ascending=False)
        
        print("\n--- Category-wise Analysis ---")
        print(f"{'Category':<15} {'Total':<12} {'Count':<8} {'Average':<12}")
        print("-" * 50)
        
        for category, row in category_summary.iterrows():
            print(f"{category:<15} ₹{row['sum']:<11.2f} {int(row['count']):<8} ₹{row['mean']:<11.2f}")
        
        # Find highest spending category
        highest_category = category_summary.index[0]
        highest_amount = category_summary.iloc[0]['sum']
        
        print(f"\n🔥 Highest Spending Category: {highest_category} (₹{highest_amount:.2f})")
        
        return category_summary
    
    def export_to_csv(self, filename='expenses_report.csv'):
        """Export all expenses to CSV file"""
        df = self.get_dataframe()
        
        if df.empty:
            print("No data to export!")
            return
        
        df.to_csv(filename, index=False)
        print(f"\n✓ Data exported to {filename}")
