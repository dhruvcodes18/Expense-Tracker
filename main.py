from expense_manager import ExpenseManager
from analytics import ExpenseAnalytics
from visualizations import ExpenseVisualizer

def print_menu():
    """Display main menu"""
    print("\n" + "="*50)
    print("       EXPENSE TRACKER - MAIN MENU")
    print("="*50)
    print("1. Add New Expense")
    print("2. View All Expenses")
    print("3. View Monthly Expenses")
    print("4. Monthly Summary Report")
    print("5. Category-wise Analysis")
    print("6. Generate Visualizations")
    print("7. Export Data to CSV")
    print("8. Exit")
    print("="*50)

def main():
    """Main program loop"""
    manager = ExpenseManager()
    analytics = ExpenseAnalytics()
    visualizer = ExpenseVisualizer()
    
    print("\n🎯 Welcome to Expense Tracker!")
    
    while True:
        print_menu()
        choice = input("\nEnter your choice (1-8): ").strip()
        
        if choice == '1':
            manager.add_expense()
        
        elif choice == '2':
            manager.view_all_expenses()
        
        elif choice == '3':
            manager.view_monthly_expenses()
        
        elif choice == '4':
            year = int(input("Enter year (YYYY): ").strip())
            month = int(input("Enter month (1-12): ").strip())
            analytics.monthly_summary(year, month)
        
        elif choice == '5':
            analytics.category_analysis()
        
        elif choice == '6':
            visualizer.generate_all_charts()
        
        elif choice == '7':
            analytics.export_to_csv()
        
        elif choice == '8':
            print("\n👋 Thank you for using Expense Tracker! Goodbye!")
            break
        
        else:
            print("\n❌ Invalid choice! Please select 1-8.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
