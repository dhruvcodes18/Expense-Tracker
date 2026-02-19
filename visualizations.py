import matplotlib.pyplot as plt
from analytics import ExpenseAnalytics

class ExpenseVisualizer:
    def __init__(self):
        """Initialize visualizer with analytics"""
        self.analytics = ExpenseAnalytics()
    
    def plot_category_pie_chart(self):
        """Create pie chart for category-wise expenses"""
        df = self.analytics.get_dataframe()
        
        if df.empty:
            print("No data available for visualization!")
            return
        
        # Group by category
        category_totals = df.groupby('category')['amount'].sum()
        
        plt.figure(figsize=(10, 6))
        plt.pie(category_totals, labels=category_totals.index, autopct='%1.1f%%', startangle=90)
        plt.title('Expense Distribution by Category')
        plt.axis('equal')
        plt.savefig('category_pie_chart.png')
        print("\n✓ Pie chart saved as 'category_pie_chart.png'")
        plt.close()
    
    def plot_category_bar_chart(self):
        """Create bar chart for category-wise expenses"""
        df = self.analytics.get_dataframe()
        
        if df.empty:
            print("No data available for visualization!")
            return
        
        # Group by category
        category_totals = df.groupby('category')['amount'].sum().sort_values(ascending=False)
        
        plt.figure(figsize=(10, 6))
        plt.bar(category_totals.index, category_totals.values, color='skyblue')
        plt.xlabel('Category')
        plt.ylabel('Amount (₹)')
        plt.title('Category-wise Spending')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig('category_bar_chart.png')
        print("\n✓ Bar chart saved as 'category_bar_chart.png'")
        plt.close()
    
    def plot_monthly_trend(self):
        """Create line chart for monthly spending trend"""
        df = self.analytics.get_dataframe()
        
        if df.empty:
            print("No data available for visualization!")
            return
        
        # Group by month
        df['month'] = df['date'].dt.to_period('M')
        monthly_totals = df.groupby('month')['amount'].sum()
        
        plt.figure(figsize=(12, 6))
        plt.plot(monthly_totals.index.astype(str), monthly_totals.values, marker='o', linewidth=2)
        plt.xlabel('Month')
        plt.ylabel('Amount (₹)')
        plt.title('Monthly Spending Trend')
        plt.xticks(rotation=45)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig('monthly_trend.png')
        print("\n✓ Line chart saved as 'monthly_trend.png'")
        plt.close()
    
    def generate_all_charts(self):
        """Generate all visualization charts"""
        print("\nGenerating visualizations...")
        self.plot_category_pie_chart()
        self.plot_category_bar_chart()
        self.plot_monthly_trend()
        print("\n✓ All charts generated successfully!")
