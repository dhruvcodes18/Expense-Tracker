from database import ExpenseDatabase
from datetime import datetime

class ExpenseManager:
    def __init__(self):
        """Initialize expense manager with database"""
        self.db = ExpenseDatabase()
        self.categories = ['Food', 'Travel', 'Shopping', 'Bills', 'Entertainment', 'Health', 'Other']
    
    def add_expense(self):
        """Interactive function to add a new expense"""
        print("\n--- Add New Expense ---")
        
        # Get date
        date_input = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
        if not date_input:
            date = datetime.now().strftime('%Y-%m-%d')
        else:
            date = date_input
        
        # Show categories
        print("\nCategories:")
        for i, cat in enumerate(self.categories, 1):
            print(f"{i}. {cat}")
        
        # Get category
        cat_choice = input("Select category (1-7): ").strip()
        try:
            category = self.categories[int(cat_choice) - 1]
        except:
            category = 'Other'
        
        # Get description
        description = input("Enter description: ").strip()
        
        # Get amount
        try:
            amount = float(input("Enter amount: ").strip())
        except ValueError:
            print("Invalid amount! Please enter a number.")
            return
        
        # Add to database
        expense_id = self.db.add_expense(date, category, description, amount)
        print(f"\n✓ Expense added successfully! (ID: {expense_id})")
    
    def view_all_expenses(self):
        """Display all expenses"""
        expenses = self.db.get_all_expenses()
        
        if not expenses:
            print("\nNo expenses found!")
            return
        
        print("\n--- All Expenses ---")
        print(f"{'ID':<5} {'Date':<12} {'Category':<15} {'Description':<20} {'Amount':<10}")
        print("-" * 70)
        
        for expense in expenses:
            exp_id, date, category, description, amount = expense
            print(f"{exp_id:<5} {date:<12} {category:<15} {description:<20} ₹{amount:<10.2f}")
    
    def view_monthly_expenses(self):
        """Display expenses for a specific month"""
        year = int(input("Enter year (YYYY): ").strip())
        month = int(input("Enter month (1-12): ").strip())
        
        expenses = self.db.get_expenses_by_month(year, month)
        
        if not expenses:
            print(f"\nNo expenses found for {year}-{month:02d}")
            return
        
        print(f"\n--- Expenses for {year}-{month:02d} ---")
        print(f"{'ID':<5} {'Date':<12} {'Category':<15} {'Description':<20} {'Amount':<10}")
        print("-" * 70)
        
        total = 0
        for expense in expenses:
            exp_id, date, category, description, amount = expense
            print(f"{exp_id:<5} {date:<12} {category:<15} {description:<20} ₹{amount:<10.2f}")
            total += amount
        
        print("-" * 70)
        print(f"Total: ₹{total:.2f}")
