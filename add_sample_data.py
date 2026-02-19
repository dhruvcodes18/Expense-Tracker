from database import ExpenseDatabase
from datetime import datetime, timedelta
import random

# Sample data
categories = ['Food', 'Travel', 'Shopping', 'Bills', 'Entertainment', 'Health', 'Other']

sample_expenses = [
    ('Food', 'Lunch at restaurant', 450),
    ('Food', 'Grocery shopping', 1200),
    ('Food', 'Coffee and snacks', 180),
    ('Travel', 'Uber ride to office', 250),
    ('Travel', 'Metro card recharge', 500),
    ('Shopping', 'New headphones', 2500),
    ('Shopping', 'Clothes shopping', 3200),
    ('Bills', 'Electricity bill', 1800),
    ('Bills', 'Internet bill', 999),
    ('Bills', 'Mobile recharge', 399),
    ('Entertainment', 'Movie tickets', 600),
    ('Entertainment', 'Netflix subscription', 649),
    ('Health', 'Gym membership', 1500),
    ('Health', 'Medicine', 350),
    ('Other', 'Gift for friend', 800)
]

# Initialize database
db = ExpenseDatabase()

# Add expenses with random dates from last 30 days
print("Adding sample expense records...")
today = datetime.now()

for i, (category, description, amount) in enumerate(sample_expenses, 1):
    # Random date within last 30 days
    days_ago = random.randint(0, 30)
    expense_date = (today - timedelta(days=days_ago)).strftime('%Y-%m-%d')
    
    # Add to database
    expense_id = db.add_expense(expense_date, category, description, amount)
    print(f"{i}. Added: {description} - ₹{amount} ({category}) on {expense_date}")

print(f"\n✓ Successfully added {len(sample_expenses)} sample expenses!")
print("Run 'python main.py' to view and analyze your expenses.")
